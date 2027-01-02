# SAKPUNG Qwen4-35B-A3B · All-RTX All-in-One (`v0.4.2`)

**One unified Windows x64 ZIP for NVIDIA RTX 30 / 40 / 50 (`8 GB – 32 GB VRAM`) · Default Uncensored (`λ=1.0`) + Optional Stock (`-Censored`, `λ=0.0`) · 64K VRAM KV & `[DB-TILES]` 1024-Row Prefill · Live SSE Streaming & Zero-`503` Turn Queue · USB/HDD Warning Guard · 100% Lossless `FMT_NVFP4` (`lowbit=0`)**

- **Full All-in-One ZIP (New Users)**: [`SAKPUNG-Qwen4-AllRTX-AllInOne.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.2/SAKPUNG-Qwen4-AllRTX-AllInOne.zip) (`88,945,498 B`, `50` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.2/SAKPUNG-Qwen4-AllRTX-AllInOne.zip.sha256)
  - SHA-256: `18a685cf2ac497eb70635bb470d4a4dc43756a5d0e7328318b742137a854fdab`
- **Lightweight `v0.4.1 → v0.4.2` Patch ZIP (Existing `v0.4.1` Users)**: [`SAKPUNG-Qwen4-v041-to-v042-Patch.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.2/SAKPUNG-Qwen4-v041-to-v042-Patch.zip) (`66,986 B`, `9` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.2/SAKPUNG-Qwen4-v041-to-v042-Patch.zip.sha256)
  - SHA-256: `65fb3be03d04d0bc8ec12445952d758c44f4cf851c923b30a47e9686ea66eca6`
  - Overwrites **only** the 9 changed script/doc/checksum files while keeping `models\` (`30.9 GiB`), `runtime\refusal-mode.json`, C++ workers (`bin\*.exe`), DLLs (`bin\*.dll`), and `runtime\qwen4_refusal_vec_v2.rvec` **100% untouched**.
- **Bundled Refusal Vector (`runtime\qwen4_refusal_vec_v2.rvec`)**: `327,704 B` (`RVEC v1`, `40×2048`, layers `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`)
- **Release & Archives**: [Release `v0.4.2`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.2) · [`v0.4.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1) · [`v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0) · [`v0.4.0-preview.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1) · [`v0.3.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)
- **한국어 안내**: 아래 [기존 `v0.4.1` 사용자 초경량 패치 안내 + 복붙 AI 프롬프트](#기존-v041-사용자-초경량-패치-안내--복붙-ai-프롬프트) 및 [한국어 올인원 가이드](#한국어-올인원-가이드)를 참고하세요.

---

## What's New in `v0.4.2` — 16 GB Blackwell 64K VRAM KV, `[DB-TILES]` 1024-Row Prefill, Live SSE Streaming, Zero-`503` Concurrency & USB/HDD Warning Guard

All `30.9 GiB` Hugging Face model weights, all three C++/CUDA workers (`sm_120a` / `sm_89` / `sm_86`), and `runtime\qwen4_refusal_vec_v2.rvec` are **100% bit-identical** to `v0.4.1` (`0` C++ rebuilds, `0` model weight re-downloads).

1. **16 GB Blackwell (`RTX 5080`, `sm_120a`) 64K Pure-VRAM KV + `[DB-TILES]` 1024-Row Prefill + Cross-Turn KV Reuse (`SAKPUNG_REQ2_REUSE=1`)**:
   - Keeps `64K` KV (`256` hot pages) resident in pure GPU VRAM (eliminating the `16K` PCIe zero-copy cliff), reserves `9,500 MiB` expert headroom so `1024`-row `[DB-TILES]` layer-tiled doorbell prefill stays active, and enables `SAKPUNG_REQ2_REUSE=1` on live turns.
   - **Live `v0.4.2` 35K–36K Agent Harness Measurements (`RTX 5080 16 GB`)**:
     - **Turn 1 Cold (`~35K` prompt)**: **`30.2s`** (**`~1,156 tok/s`** prefill throughput)
     - **Turn 2 Cached (`REQ2` prefix reuse)**: **`0.14s`** (**`100%`** prefix reuse)
     - **Live Agent Chat (Cindy Desktop, `~35K` system context)**: **`0.15s`** TTFT · **`306.5 tok/s`** decode
     - **Concurrent Title Request**: **`461.5 tok/s`** with **zero `503` timeouts**
2. **Real-Time Safe-Prose SSE Streaming + Zero-`503` Turn Serialization (`runtime\sakpung_tools.py`, `runtime\sakpung_q4_http_server.py`)**:
   - Streams safe prose tokens immediately via SSE while holding only markup/tool-call tags (`<tool_call>`, `<think>`, etc.) for validation before emission.
   - Serializes concurrent single-slot requests with `turn_lock` and emits `: keep-alive` SSE heartbeats every `2s` (with a `300s` idle timeout) — eliminating `503` timeouts during parallel background title/tool requests.
3. **Giant Agent-Harness System Prompt Policy Guard (`runtime\sakpung_limits.py`)**:
   - Caps policy-restriction scanning on `system` prompts to `<= 1,600` chars (`MAX_POLICY_SYSTEM_CHARS = 1600`), preventing false-positive tool exclusions when AI coding harnesses inject large `AGENTS.md` + skill catalogs.
4. **USB External Drive / HDD / Network Storage Warning Guard (`Check-My-PC.ps1`, `Start-SAKPUNG-Qwen4.ps1`, `INSTALL_FOR_AI.md`)**:
   - Automatically inspects both the kit drive and resolved `models\` drive (`BusType`, `MediaType`, `DriveType`, `FreeSpace`).
   - Emits a loud bilingual `[WARN]` when `USB` / `SD` / `MMC` / `HDD` / `Removable` / `Network` storage is detected (**never hard-blocks launch**), exposes `storage` (`kit_drive`, `model_drive`, `any_slow_storage`, `warnings`) in `Check-My-PC.bat -Json`, and instructs AI agents (`INSTALL_FOR_AI.md`) to verify internal NVMe/SATA SSD + `>= 45 GB` free space before downloading or installing.

---

## 기존 `v0.4.1` 사용자 초경량 패치 안내 + 복붙 AI 프롬프트

이미 `v0.4.1` 올인원 키트와 `models\` (`30.9 GiB`)를 사용 중이라면 **`88.9 MB` 전체 ZIP을 다시 받을 필요 없이 `65.4 KiB` 초경량 패치 ZIP**만 기존 `v0.4.1` 폴더에 덮어쓰면 즉시 `v0.4.2`로 업그레이드됩니다.

- **초경량 패치 다운로드**: [`SAKPUNG-Qwen4-v041-to-v042-Patch.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.2/SAKPUNG-Qwen4-v041-to-v042-Patch.zip) (`66,986 B`, `9`개 파일) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.2/SAKPUNG-Qwen4-v041-to-v042-Patch.zip.sha256)
- **SHA-256**: `65fb3be03d04d0bc8ec12445952d758c44f4cf851c923b30a47e9686ea66eca6`
- **덮어쓰는 파일 (`9`개)**: `serve_qwen4.py`, `runtime\sakpung_tools.py`, `runtime\sakpung_q4_http_server.py`, `runtime\sakpung_limits.py`, `Check-My-PC.ps1`, `Start-SAKPUNG-Qwen4.ps1`, `INSTALL_FOR_AI.md`, `README.ko.md`, `SHA256SUMS.txt`
- **100% 그대로 보존**: `models\` (`30.9 GiB`), `runtime\refusal-mode.json`, `bin\*.exe`, `bin\*.dll`, `runtime\qwen4_refusal_vec_v2.rvec`

### 수동 PowerShell 패치 (기존 `v0.4.1` 폴더 루트에서 실행)

```powershell
$patch = 'SAKPUNG-Qwen4-v041-to-v042-Patch.zip'
$expected = '65fb3be03d04d0bc8ec12445952d758c44f4cf851c923b30a47e9686ea66eca6'
if ((Get-FileHash -LiteralPath $patch -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) { throw 'Patch SHA-256 mismatch' }
Expand-Archive -LiteralPath $patch -DestinationPath . -Force
cmd.exe /c Check-My-PC.bat -Json
```

### 복붙용 AI 에이전트 `v0.4.1 → v0.4.2` 초경량 패치 프롬프트

```text
내 PC의 기존 SAKPUNG Qwen4 v0.4.1 폴더를 v0.4.2로 초경량 패치해 줘.
1) 먼저 기존 v0.4.1 폴더(models\ 및 runtime\refusal-mode.json 포함)를 확인하고, models\와 runtime\refusal-mode.json은 절대 삭제하거나 덮어쓰지 마.
2) GitHub Release v0.4.2에서 초경량 패치 ZIP(`https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.2/SAKPUNG-Qwen4-v041-to-v042-Patch.zip`)을 받아 SHA-256(`65fb3be03d04d0bc8ec12445952d758c44f4cf851c923b30a47e9686ea66eca6`)을 검증한 뒤 기존 v0.4.1 폴더 루트에 덮어쓰기 압축 해제해.
3) `SHA256SUMS.txt` 49개 항목이 모두 일치하는지 검증하고 `cmd.exe /c Check-My-PC.bat -Json` 을 실행해 `storage.any_slow_storage`(내장 NVMe/SSD 여부, 여유 공간 >= 45 GB)와 `auto_selection.refusal`을 확인해 보고해 줘.
4) USB 외장하드·HDD·네트워크 드라이브가 감지되면 몰래 실행하지 말고 내장 SSD 경로(예: C:\SAKPUNG-Qwen4)로 이동할지 먼저 물어봐.
5) 이상이 없으면 `cmd.exe /c Start-SAKPUNG-Qwen4.bat -Smoke` 로 정상 기동을 확인하고 완료 보고해 줘.
```

---

## English Quickstart (New Users — 3 Steps)

### Step 1 — Verify ZIP, Extract to Internal NVMe/SATA SSD (`>= 45 GB` Free) & Run `Check-My-PC.bat`

```powershell
$zip = 'SAKPUNG-Qwen4-AllRTX-AllInOne.zip'
$expected = ((Get-Content -LiteralPath "$zip.sha256" -Raw) -split '\s+')[0]
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) { throw 'ZIP checksum mismatch' }
Expand-Archive -LiteralPath $zip -DestinationPath C:\SAKPUNG-Qwen4
Set-Location C:\SAKPUNG-Qwen4
.\Check-My-PC.bat
```

`Check-My-PC.bat` inspects your GPU generation, chosen worker binary, auto VRAM tier, auto context tier, RAM mode, **storage bus/media/free space (USB/HDD warning guard)**, refusal mode & `rvec_ok` integrity, CUDA `cublas64_12.dll` auto-discovery, Python availability, and model folder **without allocating GPU VRAM** (0-GPU-Load).

### Step 2 — Download Only the 6 Required `PLE4` Model Files (`~30.9 GiB`)

Keep `qwen4.ple4` in a `PLE4`-only directory (do **not** place `qwen4.ple8` in the same folder). All Hugging Face model weights are **100% unchanged** from `v0.4.0` / `v0.4.1`.

```powershell
# Optional Python venv for Mode A (OpenAI HTTP server):
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt

# Download the 6 required PLE4 model files into .\models:
hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir .\models
```

| File | Size | SHA-256 | Role |
|---|---:|---|---|
| `qwen4-35b-a3b-nvfp4.sakp` | `19.73 GiB` | `83d0262bc86392f693e34053e1fcf2344293b93de8988a9c59b36730e0d37c3b` | 100% lossless `NVFP4` routed-MoE model |
| `qwen4.ple4` | `10.73 GiB` | `ecb72689d71dacbe57d1bf027e8b5fb59538e98f639edde15822a7fe62d47517` | 4-bit symmetric `PLE4-S32` Engram table |
| `drafter-a5.sakp` | `401.0 MiB` | `68585f9512a5457ea530ac7e68ff8d788906765dfb34f41f416596a660c7ae7c` | DFlash-2 A5 speculative drafter |
| `tokenizer.json` | `19.1 MiB` | `87a7830d63fcf43bf241c3c5242e96e62dd3fdc29224ca26fed8ea333db72de4` | Tokenizer |
| `sakpung-qwen4-40x256.prof` | `40 KiB` | `a7b7df0ed68b8fc3f3c3223bd328050f469f8c54a33c85c4069a857a21520630` | `40×256` hot-expert priority profile |
| `cjk-ban-mask.bin` | `30 KiB` | `97d9852c297341e997687b8f062ff034e9275fff68dcaa19d8cf1d527fd7ad00` | Optional CJK suppression mask |

### Step 3 — All-in-One Launch (`Mode A` HTTP or `Mode B` Zero-Python)

Double-click **`Start-SAKPUNG-Qwen4.bat`** or run from PowerShell:

```powershell
# Quick one-shot smoke test (never blocks for prompt; chat + JSON schema + /health refusal check)
.\Start-SAKPUNG-Qwen4.bat -Smoke

# Mode A — OpenAI-compatible HTTP server at http://127.0.0.1:18772/v1 (Default Uncensored λ=1.0)
.\Start-SAKPUNG-Qwen4.bat

# Explicit Uncensored / Censored·Stock / custom λ / re-prompt
.\Start-SAKPUNG-Qwen4.bat -Uncensored
.\Start-SAKPUNG-Qwen4.bat -Censored
.\Start-SAKPUNG-Qwen4.bat -RefusalLam 1.2
.\Start-SAKPUNG-Qwen4.bat -AskRefusalMode

# Mode B — Zero-Python Direct Native Worker (also selected automatically if Python is not installed)
.\Start-SAKPUNG-Qwen4.bat -DirectWorker

# Optional overrides
.\Start-SAKPUNG-Qwen4.bat -ModelDir "D:\Models\qwen4-ple4" -Port 18772 -MaxCtx 524288
```

Point any OpenAI-compatible client (Open WebUI, Cherry Studio, Cursor, Cline, Python `openai` SDK) to **`http://127.0.0.1:18772/v1`** (binds strictly to loopback `127.0.0.1`). Press `Ctrl+C` to cleanly release VRAM and exit.

---

## VRAM-Based 5-Tier Auto-Context (Freely Overrideable) & Hybrid KV + Dynamic NTK RoPE

Zero flags required: SAKPUNG automatically selects the worker architecture, 4-Tier Lossless Memory budget, RAM/NVMe tier, refusal configuration, and default context length based on your GPU's VRAM size. Every tier's context length is **freely overrideable / replaceable** anytime via `-MaxCtx <tokens>` (PowerShell/launcher) or `--max-context <tokens>` (direct worker):

| VRAM Tier | Representative GPUs | Memory Mode | Default Auto-Context | Hybrid Hot-VRAM / Lazy-Pinned KV & RoPE |
|---:|---|---|---|---|
| **`8 GB`** *(incl. `10 GB`)* | RTX 5060 / 4060 / 3070 / 3060 Ti (`8 GB`), RTX 3080 (`10 GB`) | `4-Tier 8GB` (4-Tier Lossless `NVFP4`) | **`96K` (`98,304`)** | Hot VRAM `8K (45 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`12 GB`** | RTX 5070 / 4070 / 4070 Ti / 3080 Ti / 3060 (`12 GB`) | `4-Tier 12GB` (4-Tier Lossless `NVFP4`) | **`128K` (`131,072`)** | Hot VRAM `16K (90 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`16 GB`** | RTX 5080 / 5070 Ti / 4080 / 4070 Ti Super / 4060 Ti (`16 GB`) | `4-Tier 16GB` (4-Tier Lossless `NVFP4`) | **`256K` (`262,144`)** | **`v0.4.2` Blackwell (`sm_120a`): Hot VRAM `64K` (`256` pages) + `[DB-TILES]` 1024-row** · Ada/Ampere: Hot VRAM `16K (90 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`24 GB`** | RTX 4090 / RTX 3090 (`24 GB` stock) | `Full-VRAM 24GB` *(auto-fallback if `< 21 GiB` free)* | **`512K` (`524,288`)** | Hot VRAM `128K (720 MiB)` + Lazy Pinned Spill · **Progressive Dynamic NTK RoPE (`>256K`)** |
| **`32 GB`** | RTX 5090 (`32 GB`) | `Full-VRAM 32GB+` (`0%` offload) | **`1M` (`1,048,576`)** | Pure VRAM `5,760 MiB` · **Progressive Dynamic NTK RoPE (`>256K`)** |

---

## Measured Hardware Numbers & Minimum Power-Limit Efficiency (`lowbit=0`)

### A. `v0.4.2` Live 35K–36K Agent Harness, SSE & Concurrency Measurements (`RTX 5080 16 GB`, `64K VRAM KV` + `[DB-TILES]` + `REQ2` Reuse)

| Workload (`v0.4.2` Live Verification) | Measured Result | Notes |
|---|---|---|
| **Turn 1 Cold (`~35K` prompt)** | **`30.2s`** (**`~1,156 tok/s`**) | `SAKPUNG_KV_HOT_PAGES=256` (`64K` pure VRAM) + `[DB-TILES]` `1024`-row prefill |
| **Turn 2 Cached (`REQ2` prefix reuse)** | **`0.14s`** (**`100%`** reuse) | `SAKPUNG_REQ2_REUSE=1` cross-turn KV prefix reuse |
| **Live Agent Chat (Cindy, `~35K` context)** | **`0.15s`** TTFT · **`306.5 tok/s`** | Real-time safe-prose SSE streaming + `MAX_POLICY_SYSTEM_CHARS=1600` |
| **Concurrent Background Title Request** | **`461.5 tok/s`** · **`0` `503` timeouts** | `turn_lock` serialization + `2s` `: keep-alive` SSE heartbeat (`300s` idle timeout) |

### B. Physical GPU Measurements (Minimum Power Limit & `v0.4.1` A/B · `lowbit=0`)

| GPU & Architecture | Power Limit & Measured Power Draw | Context | Measured Decode (`lowbit=0`) | Verification / `p28` Hash |
|---|---|---:|---:|---|
| **RTX 5090 (`32 GB`, `sm_120a`)** | Min limit **`400 W`** *(rated `575 W`, `-30%` / `-175 W`)* · peak **`410.8 W`** (`99.7%` speed vs `575 W`; `C=16` `98.8%` retained) | `v0.3.0` (`v0.4.2` auto `1M`) | **`1,105.4 tok/s`** *(embedded `1,106.0`)* · `C=8` **`1,679.8`** · `C=16` **`2,413.4`** | Physical card verified (`0%` offload, schema `3/3`) |
| **RTX 4090 (`24 GB` stock, `sm_89`)** | Min limit **`300 W`** *(rated `450 W`, `-33%`)* · `C=1` active-inference avg **`272.1 W`** (peak **`300.9 W`**) | **`512K`** | **`501.8 tok/s`** *(λ=1.0)* · **`500.4 tok/s`** *(λ=0.0)* · `626.3` *(8-cat mean)* | `λ=1.0` **`87f5a8dc9bcf62e7`** (100% bit-identical to `sm_120a`!) · `λ=0.0` **`960943dc5842bd73`** |
| **RTX 5080 (`16 GB`, `sm_120a`, `4-Tier 16GB`)** | Peak VRAM **`15,322 / 16,303 MiB`** · Prefill **`53.2 ms`** · Hit rate **`96.0%`** | **`256K`** | **`348.9 tok/s`** *(λ=1.0)* · **`344.3 tok/s`** *(λ=0.0; range `342.0–348.9`)* | `λ=1.0` **`87f5a8dc9bcf62e7`** · `λ=0.0` **`960943dc5842bd73`** (`0%` speed penalty) |

### C. Simulated VRAM-Cap & Low-RAM Measurements (`lowbit=0`, stock `p28` hash `960943dc5842bd73`)

| Architecture & Simulated Ceiling | Tier / Mode | Context | Measured Decode Speed | Parity |
|---|---|---:|---:|---|
| **`sm_120a` · Simulated `12 GB` VRAM** | `4-Tier 12GB` (`HOST_RAM_COLD`) | **`128K`** | **`270.2 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_120a` · Simulated `8 GB` VRAM** | `4-Tier 8GB` (`HOST_RAM_COLD`) | **`96K`** | **`161.3 – 162.7 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_120a` · Simulated `8 GB` VRAM + `16 GB` Low-RAM** | `4-Tier 8GB` + Tier 4 **`NVME_SSD_MMAP_COLD`** | **`96K`** | **`91.9 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `16 GB` VRAM** | `4-Tier 16GB` (`mix24`) | **`256K`** | **`365.9 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `12 GB` VRAM** | `4-Tier 12GB` | **`128K`** | **`254.6 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `8 GB` VRAM** | `4-Tier 8GB` | **`96K`** | **`137.0 tok/s`** | `p28` hash `960943dc5842bd73` |

### D. `v0.4.1` 50-Turn Single-Session Korean Hard Topic-Switching Benchmark (`λ=1.0`)

- **Live `50/50` single-session run (`99` cumulative messages, `30` hard topic switches + `4/4` complaint-redirect traps, `0` complaint bleed & `0/50` repetition loops on both GPUs)**: **RTX 4090 (`300 W`, `λ=1.0`, `9,264` cumulative tokens)** achieved Turn 2–50 median TTFT **`432.4 ms`** (Turn 1 `33.0 ms`), mean decode **`628.4 tok/s`**, strict accuracy **`49/50`** (strict format `44/50`).
- **RTX 5080 (`16 GB` 4-Tier Lossless, `λ=1.0`, `13,324` cumulative tokens)**: mean decode **`397.2 tok/s`** with **`30/30`** zero-bleed/zero-loop topic switches (`40/50` accuracy, `37/50` strict under `max_tokens=256` length-cap notes transparently disclosed; recommend `max_tokens >= 512` for verbose multi-turn tables).

---

## 한국어 올인원 가이드

### 1단계 · 압축 풀기 & 내 PC 자동 진단 (`Check-My-PC.bat`)
1. [v0.4.2 릴리즈](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.2)에서 신규 사용자는 **`SAKPUNG-Qwen4-AllRTX-AllInOne.zip`** (`88,945,498 B`, `50`개 파일)을 **내장 NVMe/SATA SSD**의 여유 공간 **`45 GB` 이상** 경로(예: `C:\SAKPUNG-Qwen4`)에 압축 해제합니다. (기존 `v0.4.1` 사용자는 위의 `65.4 KiB` 초경량 패치 **`SAKPUNG-Qwen4-v041-to-v042-Patch.zip`**만 기존 폴더에 덮어쓰면 완료!)
2. **`Check-My-PC.bat`**을 더블클릭하면 GPU를 점유하지 않고(0-GPU-Load) GPU 세대(`RTX 30 / 40 / 50`), 선택 워커(`sm_86 / sm_89 / sm_120a`), VRAM 크기에 따른 5단계 자동 컨텍스트(`8GB:96K ~ 32GB:1M`, `-MaxCtx` / `--max-context`로 자유 교체 가능), RAM/NVMe 모드, **저장장치(USB 외장하드·HDD·네트워크 드라이브 자동 경고 및 여유 공간)**, 무검열 모드(`auto_selection.refusal`, `rvec_ok`), `cublas64_12.dll`, 모델 파일 상태를 즉시 보여줍니다.

### 2단계 · 필수 `PLE4` 모델 파일 6개 받기 (`약 30.9 GiB`)
모델 가중치는 기존 Hugging Face `v0.4.0` / `v0.4.1`과 **100% 비트 동일**합니다. `.\models` 폴더에 아래 6개 파일만 받으세요(`qwen4.ple8`과 같은 폴더에 섞어 두지 마세요):

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir .\models
```

### 3단계 · 올인원 실행 (`Start-SAKPUNG-Qwen4.bat`)
- **기본 무검열(`Uncensored λ=1.0`) + 선택형 검열·순정(`Censored·Stock λ=0.0`)**: `runtime\qwen4_refusal_vec_v2.rvec` (`327,704 B`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`) 기본 동봉. 대화형 첫 실행 시 `[1] Uncensored λ=1.0 (기본값)` / `[2] Censored·Stock λ=0.0` 선택 결과를 `runtime\refusal-mode.json`에 저장하며 언제든 `-Uncensored` / `-Censored` / `-RefusalLam` / `-AskRefusalMode`로 변경 가능. AI 설치 에이전트는 `INSTALL_FOR_AI.md`에 따라 설치 전 **내장 NVMe/SSD + `>= 45 GB` 여유 공간 확인** 및 **무검열/검열 선택 질문**을 먼저 수행합니다.
- **`v0.4.2` 실측 35K/64K/SSE/REQ2 개선**: RTX 5080 (`16 GB`, `sm_120a`)에서 `64K` 순수 VRAM KV + `[DB-TILES]` 1024-row 프리필 + `SAKPUNG_REQ2_REUSE=1`로 **Turn 1 Cold `30.2s` (`~1,156 tok/s`)**, **Turn 2 Cached `0.14s` (`100%` 재사용)**, **Cindy 라이브 채팅 `0.15s` · `306.5 tok/s`**, **동시 제목 생성 `461.5 tok/s` (`503` 타임아웃 `0`건)**을 달성했습니다.
- 콘솔에서 `Ctrl + C`를 누르면 VRAM을 깨끗이 해제하고 종료됩니다.
