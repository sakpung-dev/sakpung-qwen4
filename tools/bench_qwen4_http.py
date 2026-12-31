#!/usr/bin/env python3
"""Minimal zero-dependency HTTP benchmark helper for SAKPUNG Qwen4 OpenAI-compatible servers.

Measures single-request (c=1) TTFT, decode tok/s, and optional JSON validation over SSE streaming,
and saves a reproducible JSON report you can share in GitHub issues (e.g. RTX 3090 / 16 GB / 12 GB).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

DEFAULT_PROMPTS = [
    ("prose", "Write a concise technical explanation of how Mixture-of-Experts models route tokens through sparse experts, including trade-offs between memory bandwidth and active compute.", False),
    ("code", "Write a clean Python function `merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]` with type hints, docstring, edge-case handling, and three unit tests using assert.", False),
    ("json", 'Return ONLY minified valid JSON matching {"gpu": string, "status": "ok"|"warn", "score": integer, "tags": [string, string]} summarizing a local inference health check.', True),
    ("korean", "로컬 환경에서 35B급 MoE 모델을 단일 소비자 그래픽카드로 빠르게 돌릴 때 중요한 핵심 요소 세 가지를 간결하게 설명해 주세요.", False),
]


def query_gpu() -> str:
    try:
        out = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.total,power.limit",
                "--format=csv,noheader",
            ],
            stderr=subprocess.DEVNULL,
            timeout=5,
        )
        return " | ".join(line.strip() for line in out.decode("utf-8", errors="replace").splitlines() if line.strip())
    except Exception:
        return "unknown"


def stream_chat(base_url: str, model: str, prompt: str, max_tokens: int, temperature: float, api_key: str | None) -> dict:
    url = base_url.rstrip("/") + "/v1/chat/completions"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": True,
        "stream_options": {"include_usage": True},
    }
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")

    t0 = time.perf_counter()
    t_first: float | None = None
    chunks: list[str] = []
    usage: dict = {}
    with urllib.request.urlopen(req, timeout=180) as resp:
        for raw in resp:
            line = raw.decode("utf-8", errors="replace").strip()
            if not line.startswith("data:"):
                continue
            body = line[5:].strip()
            if body == "[DONE]":
                break
            evt = json.loads(body)
            if evt.get("usage"):
                usage = evt["usage"]
            choices = evt.get("choices") or []
            if choices:
                delta = (choices[0].get("delta") or {}).get("content") or ""
                if delta:
                    if t_first is None:
                        t_first = time.perf_counter()
                    chunks.append(delta)
    t_end = time.perf_counter()
    text = "".join(chunks)
    comp_tokens = int(usage.get("completion_tokens") or 0)
    prompt_tokens = int(usage.get("prompt_tokens") or 0)
    if t_first is None:
        return {"ok": False, "error": "no content tokens received", "e2e_ms": (t_end - t0) * 1000.0}
    ttft_ms = (t_first - t0) * 1000.0
    decode_s = max(t_end - t_first, 1e-6)
    gen_for_rate = max(comp_tokens - 1, 1) if comp_tokens > 0 else max(len(chunks) - 1, 1)
    return {
        "ok": True,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": comp_tokens,
        "ttft_ms": round(ttft_ms, 2),
        "e2e_ms": round((t_end - t0) * 1000.0, 2),
        "decode_tps": round(gen_for_rate / decode_s, 2),
        "text": text,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Zero-dependency c=1 HTTP benchmark for SAKPUNG Qwen4")
    ap.add_argument("--url", default="http://127.0.0.1:8080", help="Server base URL (without /v1)")
    ap.add_argument("--model", default="qwen4", help="Model ID passed to /v1/chat/completions")
    ap.add_argument("--max-tokens", type=int, default=128)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--warmup", type=int, default=1)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--api-key", default=None)
    ap.add_argument("--out", default="bench_qwen4_result.json")
    args = ap.parse_args()

    gpu_info = query_gpu()
    print(f"SAKPUNG Qwen4 HTTP Benchmark  |  URL={args.url}  |  GPU={gpu_info}")
    print(f"max_tokens={args.max_tokens}  temperature={args.temperature}  warmup={args.warmup}  runs={args.runs}\n")

    # Warmup
    for _ in range(max(args.warmup, 0)):
        _ = stream_chat(args.url, args.model, "Reply with OK.", 16, 0.0, args.api_key)

    results = []
    cat_means = []
    for name, prompt, expect_json in DEFAULT_PROMPTS:
        runs_data = []
        json_ok = 0
        for _ in range(max(args.runs, 1)):
            r = stream_chat(args.url, args.model, prompt, args.max_tokens, args.temperature, args.api_key)
            if expect_json and r.get("ok"):
                try:
                    parsed = json.loads(r["text"].strip())
                    if isinstance(parsed, dict) and {"gpu", "status", "score", "tags"}.issubset(parsed.keys()):
                        json_ok += 1
                        r["json_valid"] = True
                    else:
                        r["json_valid"] = False
                except Exception:
                    r["json_valid"] = False
            r.pop("text", None)
            runs_data.append(r)
        ok_runs = [x for x in runs_data if x.get("ok")]
        mean_dec = sum(x["decode_tps"] for x in ok_runs) / len(ok_runs) if ok_runs else 0.0
        mean_ttft = sum(x["ttft_ms"] for x in ok_runs) / len(ok_runs) if ok_runs else 0.0
        cat_means.append(mean_dec)
        extra = f"  json_valid={json_ok}/{len(ok_runs)}" if expect_json else ""
        print(f"  {name:8s}  ok={len(ok_runs)}/{len(runs_data)}  ttft={mean_ttft:6.1f} ms  decode={mean_dec:7.2f} tok/s{extra}")
        results.append({"workload": name, "mean_ttft_ms": round(mean_ttft, 2), "mean_decode_tps": round(mean_dec, 2), "runs": runs_data})

    overall = round(sum(cat_means) / len(cat_means), 2) if cat_means else 0.0
    print(f"\nOverall 4-prompt mean decode: {overall:.2f} tok/s")
    report = {
        "url": args.url,
        "gpu": gpu_info,
        "settings": {"max_tokens": args.max_tokens, "temperature": args.temperature, "warmup": args.warmup, "runs": args.runs},
        "overall_mean_decode_tps": overall,
        "workloads": results,
    }
    Path(args.out).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved report to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
