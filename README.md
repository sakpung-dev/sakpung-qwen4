# SAKPUNG (삭풍) — Qwen4-35B-A3B (NVFP4 + PLE8)

High-throughput Windows x64 CUDA inference runtime for **Qwen4-35B-A3B** (`NVFP4 + PLE8 + DFlash-2`).
All benchmarks below were measured under **power-limited setups** — **RTX 5090 at `400 W`** (stock `575 W`) and **RTX 4090 (stock 24 GB, unmodded) at `300 W`** (stock `450 W`) — with all `10,240` routed experts resident in GPU VRAM (`0%` expert offload).

![SAKPUNG Qwen4-35B-A3B Main Benchmark Card](media/SAKPUNG-Qwen4-RTX.png)

> **Release model (Core Open-Source + Prebuilt Runtime Archives):** The clean-room **`v0.1.0` core engine source** (`sakpung-qwen4-v0.1.0-source.zip`, Apache-2.0) is openly available. The latest **`v0.3.0` Windows x64 archives** (`sm120a` / `sm89` / `sm86`) bundle optimized runtime binaries with tuned defaults embedded (no external tuning JSON required); full source publication will follow community feedback. Model weights and benchmark source files are not included — see `MODEL-SHA256SUMS.txt` and `THIRD_PARTY_NOTICES.md`.

---

## Highlights

- **Stock 24 GB RTX 4090, no 48 GB mod needed:** Model body (`NVFP4`, `21.18 GB`) stays 100% in VRAM while `PLE8` (`20.48 GB`) resides in host RAM, delivering **`626.3 tok/s`** (`8`-category mean) at **`300 W`**.
- **RTX 5090 (`32 GB`, `400 W`):** **`1,105.4 tok/s`** `C=1` baseline (`1,106.0 tok/s` verified on the embedded-defaults `v0.3.0` binary without any external config file; `JSON 1,050.1 tok/s`, schema `3/3`, pattern `3/3`, first token `96.4 ms`).
- **Multi-slot scaling (`RTX 5090`, `400 W`):** **`C=8` `1,679.8 tok/s`** (`78.3 W` avg) · **`C=16` `2,413.4 tok/s`** (`90.3 W` avg). Heterogeneous 8-way mixed lengths cut TTFT by **`-46.6%`** (`3,235.6 → 1,727.0 ms`, wall **`+79.6%`**).
- **Concurrent JSON Schema:** `RTX 5090` `16` concurrent guided requests pass **`16/16`**, `601 ms` true overlap (**`15.86×`** window / **`14.97×`** E2E vs serial). `RTX 4090` stock `24 GB` runs **`2`-slot true concurrent JSON** (`1,152 ms` overlap, `2/2` valid; mixed `724 ms` overlap).
- **Korean 50-turn conversation regression (`RTX 5090`, `400 W`):** **`50/50`** completed, **`50/50`** request/response hash match, `161 → 5,136` input tokens, `T2..50` median TTFT **`174.0 ms`**, `0` corruption hits (`16/19` fixed assertions).
- **Long-context prefill (`RTX 4090`, `300 W`):** `8K` in **`791.4 ms`** (**`10,360.6 tok/s`**), `12K` in **`1,338.6 ms`** (**`9,178.2 tok/s`**, decode **`324.2 tok/s`**).

---

## System Requirements

| Component | Requirement |
|---|---|
| OS | Windows 10/11 x64 |
| GPU | **RTX 5090** (`32 GB`, `sm120a`, verified) · **RTX 4090** (`24 GB` stock, `sm89`, verified) · **RTX 3090** (`24 GB`, `sm86`, build verified / live benchmark pending) |
| System RAM | **`32 GB` minimum**, **`64 GB+` recommended** (`PLE8` `20.48 GB` stays in host RAM) |
| Disk | `~45 GB` free for the 5 required model files |
| Runtime | Python `3.10+`, NVIDIA driver for CUDA `12.8`, CUDA `12.8` runtime DLLs (including cuBLAS) on `PATH` |

---

## One-Shot Install & Quickstart (Windows x64)

### 1. Download the matching release archive

From [Releases (`v0.3.0`)](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0), download one archive for your GPU and extract it (each `v0.3.0` ZIP includes the binary, HTTP server, Python bridges, `mix-train80.bin` `327,680 B` token-ID lexicon table with no plain-text payload, one-click PowerShell launcher, and internal `SHA256SUMS.txt`):

| Archive | Size | SHA-256 | Target & Status |
|---|---:|---|---|
| `sakpung-qwen4-v0.1.0-source.zip` | `2,415,311 B` | `7f2a1242d59f86e587ef3daea7a4ac013fca0dde7275787b2785b4af8e63142f` | Apache-2.0 clean-room core source |
| `sakpung-qwen4-v0.3.0-win64-sm120a.zip` | `20,238,632 B` | `77d927b391ba6b664e16ebc712a73a281569f60570bbce55975c3f8f33ffad42` | **RTX 5090 (`32 GB`)** — verified (embedded defaults, no config file) |
| `sakpung-qwen4-v0.3.0-win64-sm89.zip` | `21,815,867 B` | `957357fe420a15e16efd48d56240c8d59d9d6811e9722f4d03b9d1d2430c5a9f` | **RTX 4090 stock (`24 GB`)** — `626.5 tok/s` verified on prior binary; embedded-defaults rebuild verified at compile time (re-smoke pending while GPU idle) |
| `sakpung-qwen4-v0.3.0-win64-sm86.zip` | `22,338,807 B` | `1584c49942554d97ac71d4b60ed96a9a932d39fcfbd44e7ad9765d0cf9ad84be` | **RTX 3090 (`24 GB`)** — native build verified (`SAKPUNG_ENABLE_HW_PDL=0`), live benchmark pending |

### 2. Install Python dependencies & download ONLY the 5 required model files

Do **not** download the whole Hugging Face repo (it also contains legacy drafters and `qwen4.ple4`). Download only the 5 files below:

```powershell
python -m pip install -r requirements.txt
python -m pip install -U huggingface_hub

hf download sakpung/Qwen4-35B-A3B-NVFP4 `
  qwen4-35b-a3b-nvfp4.sakp `
  qwen4.ple8 `
  tokenizer.json `
  cjk-ban-mask.bin `
  drafter-a5.sakp `
  --local-dir .\models
```

Checksums are in [`MODEL-SHA256SUMS.txt`](MODEL-SHA256SUMS.txt). Recommended drafter: `drafter-a5.sakp` (`420,457,088 B`, SHA-256 `68585f9512a5457ea530ac7e68ff8d788906765dfb34f41f416596a660c7ae7c`).

### 3. Launch the OpenAI-compatible HTTP server (`http://127.0.0.1:8080`)

```powershell
# RTX 5090 — default multi-slot (16 slots x 4096 ctx)
powershell -ExecutionPolicy Bypass -File .\start_5090.ps1 -ModelDir .\models -Drafter .\models\drafter-a5.sakp

# RTX 5090 — C=1 peak latency mode (16K ctx)
powershell -ExecutionPolicy Bypass -File .\start_5090.ps1 -ModelDir .\models -Drafter .\models\drafter-a5.sakp -MaxSlots 1 -SlotCtx 16384 -MaxCtx 16384 -SpecBlock 8

# RTX 4090 stock 24 GB (300 W tested)
powershell -ExecutionPolicy Bypass -File .\start_4090.ps1 -ModelDir .\models -Drafter .\models\drafter-a5.sakp

# RTX 3090 24 GB (build verified, live benchmark pending)
powershell -ExecutionPolicy Bypass -File .\start_3090.ps1 -ModelDir .\models -Drafter .\models\drafter-a5.sakp
```

Optional launcher flags: `-Port 8080 -Gpu 0 -Python python`.

### 4. Verify the server (smoke test)

```powershell
curl.exe -s http://127.0.0.1:8080/v1/chat/completions `
  -H "Content-Type: application/json" `
  -d '{"model":"qwen4","messages":[{"role":"user","content":"Reply with OK."}],"max_tokens":16,"temperature":0}'
```

Point any OpenAI-compatible client or web UI (Open WebUI, SillyTavern, Cursor, Cline, Python `openai` SDK) to base URL **`http://127.0.0.1:8080/v1`** (no API key required).

### Troubleshooting

- **`cublas64_12.dll` not found:** Install CUDA `12.8` runtime and ensure `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin` is on `PATH`.
- **Host RAM pressure / slow startup:** `qwen4.ple8` (`20.48 GB`) stays in host RAM; close heavy apps on `32 GB` hosts or use `64 GB+` RAM.
- **Port `8080` already in use:** Pass `-Port 18080` to the launcher script.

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

See [`benchmarks/summary-v030.json`](benchmarks/summary-v030.json) for machine-readable numbers (including multi-slot, concurrent JSON, embedded-defaults binary verification, and 4090 `4K`/`8K`/`12K` results).

---

## Quantization & Memory Layout

- **Model weights (`NVFP4`, `21.18 GB`):** All `10,240` routed experts resident in GPU VRAM (`0%` expert offload).
- **Per-layer embedding (`PLE8`, `20.48 GB`):** Stored in host RAM (`128 GB` test host), enabling unmodded `24 GB` GPUs to fit the model without sacrificing VRAM.
- **KV cache (`4-bit`):** Compact footprint — `256K` KV uses **`1,440 MiB`** on RTX 5090 (`25,528 / 32,607 MiB` total); `16K` KV uses **`90 MiB`** on RTX 4090 (`22,472 / 24,564 MiB` total).

---

## Repository Layout

```text
.
├── README.md                  # Setup, benchmarks, and Korean summary
├── MODEL-SHA256SUMS.txt       # Checksums for Hugging Face weights & drafter-a5.sakp
├── requirements.txt           # Python runtime dependencies (tokenizers, jsonschema, referencing)
├── benchmarks/summary-v030.json
├── media/SAKPUNG-Qwen4-*.png  # 4 Retina benchmark summary cards
├── LICENSE                    # Apache-2.0
├── NOTICE
└── THIRD_PARTY_NOTICES.md
```

---

## Honest Limitations

- **RTX 3090 (`sm_86`):** Clean native build verified only; no in-house hardware benchmark yet. Community reports are welcome.
- **RTX 4090 (`sm_89`) embedded-defaults binary:** Rebuilt cleanly with zero CUDA changes; re-smoke on the `4090` card is queued until the card is idle (the prior identical-kernel binary verified `626.5 tok/s`).
- **Korean 50-turn fixed checks:** `16/19` passed (`50/50` turns completed, `alerts=[]`). Three failed fixed assertions: early mention of the internal confirmation word in turn 1, a formatting difference on the turn-13 cost figure (value correct), and one omitted boolean in a schema-less JSON response in turn 20. Final 50-turn summary passed.
- **Structured output scope:** Schema-guided decoding applies when an explicit JSON schema is supplied via API; schema-less natural-language JSON prompts use unconstrained decoding.
- **Different output lengths on `same-prose-c8`:** The before/after comparison had different stop lengths (`35` vs `256` tokens), so only TTFT (`-49.5%`) and per-stream sum are compared in the summary sheet.
- **Baseline quality note:** Core `v0.1.0` measured `WikiText-2 PPL 9.9686` (`NVFP4 + PLE8`); not re-measured in `v0.3.0`.

---

## License & Source Scope

Released under [`LICENSE`](LICENSE) (Apache-2.0). The `v0.1.0` clean-room core engine source is distributed in `sakpung-qwen4-v0.1.0-source.zip`; newer `v0.3.0` binaries are distributed as Windows x64 archives while we gather community feedback before deciding on full source publication. Third-party model weights, tokenizers, and benchmark datasets remain governed by their respective upstream licenses; see [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

## 한국어 요약

**SAKPUNG(삭풍)** 은 **Qwen4-35B-A3B (`NVFP4 + PLE8 + DFlash-2`)** 를 단일 소비자 GPU에서 **저전력 제한(`RTX 5090 400 W` / `RTX 4090 순정 24 GB 300 W`)** 조건으로 구동하는 Windows x64 CUDA 추론 런타임입니다. **최적 기본값이 바이너리 안에 내장되어 별도 설정 파일 없이 바로 기동**됩니다.

- **RTX 5090 (`32 GB`, `400 W`):** `C=1` 8종 평균 **`1,105.4 tok/s`** (기본값 내장 최종 바이너리 **`1,106.0 tok/s`**, `JSON 1,050.1 tok/s`, 스키마 `3/3`, 첫 토큰 `96.4 ms`), `C=8` **`1,679.8 tok/s`**, `C=16` **`2,413.4 tok/s`**, `16`명 동시 JSON **`15.86×` (`16/16` 통과, `601 ms` 겹침)**.
- **RTX 4090 (순정 `24 GB`, `300 W`):** 48 GB 개조 없이 `C=1` 8종 평균 **`626.3 tok/s`** (이전 패키지 스모크 **`626.5 tok/s`**, `JSON 624.7 tok/s`), `8K` 프리필 **`791.4 ms` (`10,360.6 tok/s`)**, `12K` 프리필 **`1,338.6 ms` (`324.2 tok/s` 디코드)**, 2슬롯 동시 JSON `1,152 ms` 겹침 검증. *(내장 기본값 재빌드본은 4090 유휴 시 재스모크 예정.)*
- **RTX 3090 (`24 GB`):** 네이티브 빌드 통과 완료(`SAKPUNG_ENABLE_HW_PDL=0`, 실기 미측정, 제보 환영).
- **한국어 연속 50턴 (`5090 400 W`):** **`50/50` 완주**, 요청/응답 해시 **`50/50` 일치**, `2~50턴` 첫 토큰 중앙값 **`174.0 ms`**, 고정 채점 `16/19`(한계 3건 투명 공개).
- **AI 원샷 설치:** 위 `hf download` 명령으로 꼭 필요한 **5개 파일만** 받고 `.\start_5090.ps1` / `.\start_4090.ps1` / `.\start_3090.ps1` 실행 후 `http://127.0.0.1:8080/v1`에 연결하면 바로 동작합니다. (`RAM 32 GB+`, `64 GB+` 권장, CUDA `12.8` 필요.)
