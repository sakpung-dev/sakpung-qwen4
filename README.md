# SAKPUNG (삭풍) — Qwen4-35B-A3B (NVFP4 + PLE8)

High-throughput Windows x64 CUDA inference runtime for **Qwen4-35B-A3B** (`NVFP4 + PLE8 + DFlash-2`).
All benchmarks below were measured under **power-limited setups** — **RTX 5090 at `400 W`** (stock `575 W`) and **RTX 4090 (stock 24 GB, unmodded) at `300 W`** (stock `450 W`) — with all `10,240` routed experts resident in GPU VRAM (`0%` expert offload).

![SAKPUNG Qwen4-35B-A3B Main Benchmark Card](media/SAKPUNG-Qwen4-RTX.png)

> **Release model (Core Open-Source + Staged Acceleration Binaries):** The clean-room **`v0.1.0` core engine source** (`sakpung-qwen4-v0.1.0-source.zip`, Apache-2.0) is openly available so developers can inspect, verify, and build the base runtime. The latest **`v0.3.0` benchmarks** below were measured on prebuilt Windows x64 binaries (`sm120a` / `sm89` / `sm86`) that include newer runtime/scheduling optimizations not yet merged into the public source tree; full source publication will follow community feedback. Model weights and benchmark source files are not included — see `MODEL-SHA256SUMS.txt` and `THIRD_PARTY_NOTICES.md`.

---

## Highlights

- **Stock 24 GB RTX 4090, no 48 GB mod needed:** Model body (`NVFP4`, `21.18 GB`) stays 100% in VRAM while `PLE8` (`20.48 GB`) resides in host RAM, delivering **`626.3 tok/s`** (`8`-category mean) at **`300 W`**.
- **RTX 5090 (`32 GB`, `400 W`):** **`1,105.4 tok/s`** `C=1` mean (`JSON 1,050.1 tok/s`, syntax/schema `3/3`, pattern `3/3`, first token `96.4 ms`).
- **Multi-slot scaling (`RTX 5090`, `400 W`):** **`C=8` `1,679.8 tok/s`** (`78.3 W` avg) · **`C=16` `2,413.4 tok/s`** (`90.3 W` avg). Heterogeneous 8-way mixed lengths cut TTFT by **`-46.6%`** (`3,235.6 → 1,727.0 ms`, wall **`+79.6%`**).
- **Concurrent JSON Schema (`GUIDE2A`):** `RTX 5090` `16` concurrent guided requests pass **`16/16`**, finishing in **`1.53 s`** (`15.2×` vs serial `23.24 s`). `RTX 4090` stock 24 GB runs **`2`-slot true concurrent JSON** (`1,152 ms` overlap, `2/2` valid; mixed `724 ms` overlap).
- **Korean 50-turn conversation regression (`RTX 5090`, `400 W`):** **`50/50`** completed, **`50/50`** request/response hash match, `161 → 5,136` input tokens, `T2..50` median TTFT **`174.0 ms`**, `0` corruption hits.
- **Long-context prefill (`RTX 4090`, `300 W`):** `8K` in **`791.4 ms`** (**`10,360.6 tok/s`**), `12K` in **`1,338.6 ms`** (**`9,178.2 tok/s`**, decode **`324.2 tok/s`**).

---

## Visual Summary Sheets

| Sheet | File |
|---|---|
| Main summary (RTX 5090 / 4090) | [`media/SAKPUNG-Qwen4-RTX.png`](media/SAKPUNG-Qwen4-RTX.png) |
| Quantization, power, VRAM & GPU matrix | [`media/SAKPUNG-Qwen4-RTX-Detail.png`](media/SAKPUNG-Qwen4-RTX-Detail.png) |
| Multi-slot throughput & concurrent JSON | [`media/SAKPUNG-Qwen4-Parallel-Guide.png`](media/SAKPUNG-Qwen4-Parallel-Guide.png) |
| Korean 50-turn & 4090 long-context prefill | [`media/SAKPUNG-Qwen4-Korean-50.png`](media/SAKPUNG-Qwen4-Korean-50.png) |

![Detail Sheet](media/SAKPUNG-Qwen4-RTX-Detail.png)
![Parallel & Concurrent JSON](media/SAKPUNG-Qwen4-Parallel-Guide.png)
![Korean 50-Turn & Long-Context](media/SAKPUNG-Qwen4-Korean-50.png)

---

## Benchmark Summary (`SpeedBench 419e598`)

Conditions: `C=1`, target input `1,024` / max output `128`, `temperature=0`, `seed=42`, one warm-up plus three measured runs per category (arithmetic mean, first measurement, no best-of-N selection).

| GPU | VRAM | Power Limit | `8`-Cat Mean | JSON (`schema`) | Pattern | Avg / Peak Power (`250 ms`) | Status |
|---|---|---:|---:|---:|---:|---:|---|
| **RTX 5090** (Blackwell) | `32 GB` | `400 W` | **`1,105.4 tok/s`** | **`1,050.1`** (`3/3`) | **`2,095.8`** (`3/3`) | `122.9 / 410.8 W` (`C=1`) | Measured |
| **RTX 4090** (Ada) | `24 GB` stock | `300 W` | **`626.3 tok/s`** | **`624.7`** (`3/3`) | **`1,457.3`** (`3/3`) | `272.1 / 300.9 W` (`C=1`) | Measured |
| **RTX 3090** (Ampere) | `24 GB` stock | — | Build verified | — | — | — | Community benchmarks welcome |

| Category (`tok/s`) | Prose | Code | JSON | Random | Literature | Pattern | Math | Reasoning |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **RTX 5090 (`400 W`)** | `1,013.0` | `953.8` | `1,050.1` | `694.2` | `816.3` | `2,095.8` | `1,103.1` | `1,117.2` |
| **RTX 4090 (`300 W`)** | `504.5` | `511.4` | `624.7` | `365.5` | `373.7` | `1,457.3` | `623.8` | `549.4` |

See [`benchmarks/summary-v030.json`](benchmarks/summary-v030.json) for machine-readable numbers (including multi-slot, concurrent JSON, and 4090 `4K`/`8K`/`12K` results).

---

## Quantization & Memory Layout

- **Model weights (`NVFP4`, `21.18 GB`):** All `10,240` routed experts resident in GPU VRAM (`0%` expert offload).
- **Per-layer embedding (`PLE8`, `20.48 GB`):** Stored in host RAM (`128 GB` test host), enabling unmodded `24 GB` GPUs to fit the model without sacrificing VRAM.
- **KV cache (`4-bit`):** Compact footprint — `256K` KV uses **`1,440 MiB`** on RTX 5090 (`25,528 / 32,607 MiB` total); `16K` KV uses **`90 MiB`** on RTX 4090 (`22,472 / 24,564 MiB` total).

---

## Quickstart (Windows x64 Prebuilt ZIP)

### Release Archives (`v0.3.0` + `v0.1.0` Core Source)

| Archive | Size | SHA-256 | Notes |
|---|---:|---|---|
| `sakpung-qwen4-v0.1.0-source.zip` | `2.42 MB` | `7f2a1242d59f86e587ef3daea7a4ac013fca0dde7275787b2785b4af8e63142f` | Clean-room Apache-2.0 core source |
| `sakpung-qwen4-v0.3.0-win64-sm120a.zip` | `20.23 MB` | `60090e4b47293b76a0a34935de96e74071411f9393943f0fb80d528161f282ea` | **RTX 5090 (`32 GB`)** — verified (`C=1` final binary `1,099.0 tok/s`, baseline `1,105.4 tok/s`; `16` guided `15.86×` window / `14.97×` E2E) |
| `sakpung-qwen4-v0.3.0-win64-sm89.zip` | `21.81 MB` | `32d5bcf4621e95c0070421408657cef9d6b5cdf0ca843b29fd051d3914b93b31` | **RTX 4090 stock (`24 GB`)** — verified (`C=1` smoke `626.5 tok/s`, `300 W`) |
| `sakpung-qwen4-v0.3.0-win64-sm86.zip` | `22.34 MB` | `ece992e612a6f0ac6ad1276714c664d7fe34602ad9e5c7e9c68c7a33672ccded` | **RTX 3090 (`24 GB`)** — native build verified (`SAKPUNG_ENABLE_HW_PDL=0`), real-GPU benchmark pending |

Model weights and the drafter (`drafter-a5.sakp`, `68585f95...ae7c`) are hosted on Hugging Face at [`sakpung/Qwen4-35B-A3B-NVFP4`](https://huggingface.co/sakpung/Qwen4-35B-A3B-NVFP4). Each `v0.3.0` ZIP includes `mix-train80.bin` (`327,680 B` token-ID lexicon table, no plain-text payload).

1. Download the matching release archive for your GPU (`sm120a` for RTX 5090, `sm89` for RTX 4090, `sm86` for RTX 3090) and verify `SHA256SUMS.txt`.
2. Ensure Python `3.10+` and CUDA `12.8` runtime DLLs (including cuBLAS) are on `PATH`, then install Python dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Download the model files into `.\models` (see `MODEL-SHA256SUMS.txt` for exact checksums) and launch the included one-click script (`start_5090.ps1`, `start_4090.ps1`, or `start_3090.ps1`):
   ```powershell
   .\start_4090.ps1 -ModelDir .\models -Drafter .\models\drafter-a5.sakp
   ```
   *(The `start_4090.ps1` launcher (and `start_5090.ps1` / `start_3090.ps1`) automatically enables the recommended draft shortlist configuration so stock `24 GB` RTX 4090 reproduces `~626 tok/s` out of the box.)*

---

## Honest Limitations

- **RTX 3090 (`sm_86`):** Clean native build verified only; no in-house hardware benchmark yet. Community reports are welcome.
- **Korean 50-turn fixed checks:** `16/19` passed (`50/50` turns completed, `alerts=[]`). Three failed fixed assertions: early mention of the internal confirmation word in turn 1, a formatting difference on the turn-13 cost figure (value correct), and one omitted boolean in a schema-less JSON response in turn 20. Final 50-turn summary passed.
- **Structured output scope:** Schema-guided decoding applies when an explicit JSON schema is supplied via API; schema-less natural-language JSON prompts use unconstrained decoding.
- **Different output lengths on `same-prose-c8`:** The before/after comparison had different stop lengths (`35` vs `256` tokens), so only TTFT (`-49.5%`) and per-stream sum are compared in the summary sheet.

---

## License & Source Scope

Released under [`LICENSE`](LICENSE) (Apache-2.0). The `v0.1.0` clean-room core engine source is distributed in `sakpung-qwen4-v0.1.0-source.zip`; newer `v0.3.0` optimization patches are currently distributed in prebuilt Windows x64 binaries first while we gather feedback before deciding on full source publication. Third-party model weights, tokenizers, and benchmark datasets remain governed by their respective upstream licenses; see [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

## 한국어 요약

**SAKPUNG(삭풍)** 은 **Qwen4-35B-A3B (`NVFP4 + PLE8 + DFlash-2`)** 를 단일 소비자 GPU에서 **저전력 제한(`RTX 5090 400 W` / `RTX 4090 순정 24 GB 300 W`)** 조건으로 구동하는 Windows x64 CUDA 추론 런타임입니다.

- **RTX 5090 (`32 GB`, `400 W`):** `C=1` 8종 평균 **`1,105.4 tok/s`** (`JSON 1,050.1 tok/s`, 스키마 `3/3`, 첫 토큰 `96.4 ms`), `C=8` **`1,679.8 tok/s`**, `C=16` **`2,413.4 tok/s`**, `16`명 동시 JSON **`15.2×`** (`16/16` 통과, `1.53초`).
- **RTX 4090 (순정 `24 GB`, `300 W`):** 48 GB 개조 없이 `C=1` 8종 평균 **`626.3 tok/s`** (`JSON 624.7 tok/s`, 스키마 `3/3`, 첫 토큰 `147.7 ms`), `8K` 프리필 **`791.4 ms` (`10,360.6 tok/s`)**, `12K` 프리필 **`1,338.6 ms` (`324.2 tok/s` 디코드)**, 2슬롯 동시 JSON `1,152 ms` 겹침 검증.
- **RTX 3090 (`24 GB`):** 네이티브 빌드 통과 완료(실기 미측정, 제보 환영).
- **한국어 연속 50턴 (`5090 400 W`):** **`50/50` 완주**, 요청/응답 해시 **`50/50` 일치**, `2~50턴` 첫 토큰 중앙값 **`174.0 ms`**, 고정 채점 `16/19`(한계 3건 투명 공개).
- **공개 방식:** 검증된 **`v0.1.0` 코어 엔진 소스(Apache-2.0)** 를 먼저 공개하고, 최신 **`v0.3.0` 가속 변경분(멀티슬롯·동시 JSON·스케줄링 최적화)** 은 Windows x64 프리빌드 ZIP으로 선공개했습니다. 반응과 실기 제보를 보며 추가 소스 공개 범위를 결정합니다.
- 모델 가중치와 평가 원문은 포함하지 않으며, 본체 `NVFP4 21.18 GB`는 VRAM에 전량 상주(오프로딩 `0%`), `PLE8 20.48 GB`는 호스트 RAM에 배치합니다.
