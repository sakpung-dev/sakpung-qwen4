# SAKPUNG Qwen4-35B-A3B · All-RTX OneTouch (`v0.4.1`)

**One unified Windows x64 ZIP for NVIDIA RTX 30 / 40 / 50 (`8 GB – 32 GB VRAM`) · Default Uncensored (`λ=1.0`) + Optional Stock (`-Censored`, `λ=0.0`) · Zero-Flag Launch · 100% Lossless `FMT_NVFP4` (`lowbit=0`)**

Download [`SAKPUNG-Qwen4-AllRTX-OneTouch.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.1/SAKPUNG-Qwen4-AllRTX-OneTouch.zip) (`88,936,076 B`, `50` files) and its [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.1/SAKPUNG-Qwen4-AllRTX-OneTouch.zip.sha256) from [Release `v0.4.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1). Unzip it anywhere (Korean & spaces in paths supported; non-BMP emoji blocked for Windows ANSI `fopen()` safety), place the 6 required `PLE4` model files in `.\models`, and double-click **`Start-SAKPUNG-Qwen4.bat`**.

- **SHA-256 (`SAKPUNG-Qwen4-AllRTX-OneTouch.zip`)**: `dd0a15fc0a530da9a8cb07ec32a846b59109b9b20bee85cd0f2f05555352cc5b`
- **Bundled Refusal Vector (`runtime\qwen4_refusal_vec_v2.rvec`)**: `327,704 B` (`RVEC v1`, `40×2048`, layers `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`)
- **Previous Releases**: [`v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0) · [`v0.4.0-preview.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1) · [`v0.3.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)
- **한국어 안내**: 아래 [한국어 원터치 가이드](#한국어-원터치-가이드)와 AI 에이전트 설치 전 질문 규율 섹션을 참고하세요.

---

## What's New in `v0.4.1` — Default Uncensored (`λ=1.0`), Optional Stock (`λ=0.0`) & Wide-Prefill Fix

- **Default Uncensored (`λ=1.0`) with Bundled `.rvec`**: Ships with `runtime\qwen4_refusal_vec_v2.rvec` (`327,704 B`, `RVEC v1`, `40×2048`, layers `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`) enabled by default (`λ=1.0`). Zero speed penalty (`0%` overhead).
- **One-Time Interactive Selection & Persistence**: On interactive first launch, `Start-SAKPUNG-Qwen4.bat` prompts once:
  - **`[1] Uncensored λ=1.0 (Default)`** (press Enter)
  - **`[2] Censored·Stock λ=0.0`**
  The choice is persisted in **`runtime\refusal-mode.json`**. Delete `runtime\refusal-mode.json` or pass `-Uncensored`, `-Censored`, `-RefusalLam <float>`, or `-AskRefusalMode` to change anytime. Non-interactive shells, `-Smoke`, `-DryRun`, and `-NoAskRefusal` never block on input.
- **Wide-Prefill (`>64` tokens) C++/CUDA Refusal Ablation Fix**: All three worker binaries (`sm_120a` / `sm_89` / `sm_86`) now apply orthogonal refusal ablation across wide-prefill (`>64` tokens) windows in addition to normal forward, decode, and `S22` CUDA Graph rounds — `0%` speed penalty. When running stock `-Censored` (`λ=0.0`), the refusal kernel is completely skipped, preserving exact `0-ULP` parity (`p28` hash **`960943dc5842bd73`**).
- **Runtime Visibility**: HTTP `/health` exposes `"refusal_mode"`, `"refusal_lambda"`, and `"refusal_clamp"`; `Check-My-PC.bat` (`-Json`) reports `auto_selection.refusal` and `rvec_ok`.
- **AI-Agent Setup Rule (`INSTALL_FOR_AI.md`)**: Instructs AI coding/setup agents to ask the user **before launching** whether to keep the default Uncensored mode (`λ=1.0`) or install/launch in Censored/Stock mode (`-Censored`, `λ=0.0`).

---

## What Is Bundled Inside One ZIP (`50` Files)

- **Zero-flag launchers**: `Check-My-PC.bat` (0-GPU-Load hardware & environment diagnostic, `-Json` supported) and `Start-SAKPUNG-Qwen4.bat` (**Mode A**: OpenAI-compatible HTTP server at `http://127.0.0.1:18772/v1`; **Mode B**: automatic Zero-Python Direct Native C++/CUDA Worker fallback when Python is absent or `-DirectWorker` is passed).
- **3 compiled CUDA architectures** (all patched with wide-prefill refusal ablation):
  - `bin\sakpung_q4_worker_sm120a.exe` — **RTX 50 Series** (`sm_120a`, Compute Capability `>= 12.0`: RTX 5060 / 5070 / 5070 Ti / 5080 / 5090)
  - `bin\sakpung_q4_worker_sm89.exe` — **RTX 40 Series** (`sm_89`, Compute Capability `8.9 – 11.x`: RTX 4060 / 4060 Ti / 4070 / 4070 Ti / 4080 / 4090)
  - `bin\sakpung_q4_worker_sm86.exe` — **RTX 30 Series** (`sm_86`, Compute Capability `8.0 – 8.8`: RTX 3060 / 3060 Ti / 3070 / 3080 / 3080 Ti / 3090)
- **Bundled runtime assets**: `runtime\qwen4_refusal_vec_v2.rvec` (`327,704 B`), `bin\cold_ahead_table.bin` (`21.2 MB`), and Microsoft Visual C++ 14.44 CRT redistributable DLLs (`vcruntime140.dll`, `vcruntime140_1.dll`, `msvcp140.dll`, `msvcp140_atomic_wait.dll`) — no separate VC++ installer needed.
- **4-Tier Lossless `STRATA` (`FMT_NVFP4`, `lowbit=0`)**: Automatically manages `VRAM_PIN` → `VRAM_SWAP` → `HOST_RAM_COLD` (`>20 GB` RAM) → `NVME_SSD_MMAP_COLD` (`<=20 GB` RAM) with zero quality degradation (`0-ULP` parity on stock `λ=0.0`, `p28` hash `960943dc5842bd73`; cross-architecture bit-identical `p28` hash `87f5a8dc9bcf62e7` on Uncensored `λ=1.0`).

---

## English Quickstart (3 Steps)

### Step 1 — Verify ZIP, Extract & Run `Check-My-PC.bat`

```powershell
$zip = 'SAKPUNG-Qwen4-AllRTX-OneTouch.zip'
$expected = ((Get-Content -LiteralPath "$zip.sha256" -Raw) -split '\s+')[0]
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) { throw 'ZIP checksum mismatch' }
Expand-Archive -LiteralPath $zip -DestinationPath .\sakpung-qwen4-v041
Set-Location .\sakpung-qwen4-v041
.\Check-My-PC.bat
```

`Check-My-PC.bat` inspects your GPU generation, chosen worker binary, auto VRAM tier, auto context tier, RAM mode, refusal mode & `rvec_ok` integrity, CUDA `cublas64_12.dll` auto-discovery, Python availability, and model folder **without allocating GPU VRAM** (0-GPU-Load).

### Step 2 — Download Only the 6 Required `PLE4` Model Files (`~30.9 GiB`)

Keep `qwen4.ple4` in a `PLE4`-only directory (do **not** place `qwen4.ple8` in the same folder). All Hugging Face model weights are **100% unchanged** from `v0.4.0`.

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

### Step 3 — One-Touch Launch (`Mode A` HTTP or `Mode B` Zero-Python)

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

## 5-Tier Auto-Context & Hybrid KV + Dynamic NTK RoPE

Zero flags required: `strata_autodetect.py` selects the worker architecture, 4-Tier `STRATA` memory budget, RAM/NVMe tier, refusal configuration, and default context length automatically:

| VRAM Tier | Representative GPUs | Memory Mode | Default Auto-Context | Hybrid Hot-VRAM / Lazy-Pinned KV & RoPE |
|---:|---|---|---|---|
| **`8 GB`** *(incl. `10 GB`)* | RTX 5060 / 4060 / 3070 / 3060 Ti (`8 GB`), RTX 3080 (`10 GB`) | `STRATA 8GB` (4-Tier Lossless `NVFP4`) | **`96K` (`98,304`)** | Hot VRAM `8K (45 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`12 GB`** | RTX 5070 / 4070 / 4070 Ti / 3080 Ti / 3060 (`12 GB`) | `STRATA 12GB` (4-Tier Lossless `NVFP4`) | **`128K` (`131,072`)** | Hot VRAM `16K (90 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`16 GB`** | RTX 5080 / 5070 Ti / 4080 / 4070 Ti Super / 4060 Ti (`16 GB`) | `STRATA 16GB` (4-Tier Lossless `NVFP4`) | **`256K` (`262,144`)** | Hot VRAM `16K (90 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`24 GB`** | RTX 4090 / RTX 3090 (`24 GB` stock) | `Full-VRAM 24GB` *(auto-fallback if `< 21 GiB` free)* | **`512K` (`524,288`)** | Hot VRAM `128K (720 MiB)` + Lazy Pinned Spill · **Progressive Dynamic NTK RoPE (`>256K`)** |
| **`32 GB`** | RTX 5090 (`32 GB`) | `Full-VRAM 32GB+` (`0%` offload) | **`1M` (`1,048,576`)** | Pure VRAM `5,760 MiB` · **Progressive Dynamic NTK RoPE (`>256K`)** |

- **System RAM Auto-Tier**:
  - **`> 20 GB` RAM** (`32 GB / 64 GB / 128 GB` recommended): `in-RAM PLE` + `Tier 3 HOST_RAM_COLD` (`256 MiB` PLE cache).
  - **`<= 20 GB` RAM** (`16 GB` desktops/laptops): Automatic **`Tier 4 NVME_SSD_MMAP_COLD`** (`128 MiB` PLE cache, memory-mapped cold experts).
- **Bit-exact RoPE below `256K`**: For positions `< 262,144`, native Qwen4 RoPE (`theta = 1e7`) is preserved with `0-ULP` parity. Beyond `256K` (`512K` and `1M` tiers), **Progressive Dynamic NTK RoPE** (`SAKPUNG_ROPE_EXT_MODE=progressive_ntk`) engages automatically.

---

## Measured Hardware Numbers (Physical Cards vs Simulated VRAM Caps)

Every `v0.4.1` run below uses **100% lossless `FMT_NVFP4` (`lowbit=0`)**. Physical GPU A/B measurements (`λ=1.0` Default Uncensored vs `λ=0.0` Stock) and simulated VRAM-cap measurements are explicitly separated:

### A. Physical GPU Measurements (`v0.4.1` A/B & `v0.3.0` Reference)

| GPU & Architecture | Release / Mode | Context | Measured Decode (`lowbit=0`) | Verification / `p28` Hash |
|---|---|---:|---:|---|
| **RTX 5090 (`32 GB`, `400 W`, `sm_120a`)** | `v0.3.0` Full VRAM (`0%` offload, `8`-cat embedded defaults) | `16K`–`256K` (`v0.4.1` auto `1M`) | **`1,106.0 tok/s`** | Physical card verified (`1,105.4` baseline) |
| **RTX 4090 (`24 GB`, `300 W`, `sm_89`)** | `v0.4.1` `Full-VRAM 24GB` · **Default Uncensored `λ=1.0`** / Stock `λ=0.0` | **`512K`** | **`501.8 tok/s`** *(λ=1.0)* · **`500.4 tok/s`** *(λ=0.0)* · `626.3` *(`v0.3.0` 8-cat)* | `λ=1.0` **`87f5a8dc9bcf62e7`** (100% bit-identical to `sm_120a`!) · `λ=0.0` **`960943dc5842bd73`** |
| **RTX 5080 (`16 GB`, `sm_120a`)** | `v0.4.1` `STRATA 16GB` · **Default Uncensored `λ=1.0`** / Stock `λ=0.0` | **`256K`** | **`348.9 tok/s`** *(λ=1.0)* · **`344.3 tok/s`** *(λ=0.0; `v0.4.0–v0.4.1` range `342.0–348.9`)* | `λ=1.0` **`87f5a8dc9bcf62e7`** · `λ=0.0` **`960943dc5842bd73`** (`0%` speed penalty) |

### B. Simulated VRAM-Cap & Low-RAM Measurements (`lowbit=0`, stock `p28` hash `960943dc5842bd73`)

Measured by enforcing strict per-tier VRAM / host-RAM ceilings on Blackwell (`sm_120a`) and Ada (`sm_89`) hardware to validate `STRATA` tier behavior before community physical-card reports:

| Architecture & Simulated Ceiling | Tier / Mode | Context | Measured Decode Speed | Parity |
|---|---|---:|---:|---|
| **`sm_120a` · Simulated `12 GB` VRAM** | `STRATA 12GB` (`HOST_RAM_COLD`) | **`128K`** | **`270.2 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_120a` · Simulated `8 GB` VRAM** | `STRATA 8GB` (`HOST_RAM_COLD`) | **`96K`** | **`161.3 – 162.7 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_120a` · Simulated `8 GB` VRAM + `16 GB` Low-RAM** | `STRATA 8GB` + Tier 4 **`NVME_SSD_MMAP_COLD`** | **`96K`** | **`91.9 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `16 GB` VRAM** | `STRATA 16GB` (`mix24`) | **`256K`** | **`365.9 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `12 GB` VRAM** | `STRATA 12GB` | **`128K`** | **`254.6 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `8 GB` VRAM** | `STRATA 8GB` | **`96K`** | **`137.0 tok/s`** | `p28` hash `960943dc5842bd73` |

> **RTX 30 Series (`sm_86`) note**: `bin\sakpung_q4_worker_sm86.exe` is natively built with the `v0.4.1` wide-prefill refusal ablation patch and bundled in the ZIP with automatic Compute Capability `8.0–8.8` selection; live physical-card benchmarks from community RTX 3060 / 3070 / 3080 / 3090 owners are welcome.

---

## Deterministic CLI & AI-Agent Automation (`INSTALL_FOR_AI.md`)

> **AI-Agent Setup Rule**: Before launching `Start-SAKPUNG-Qwen4.bat` on a user's machine, AI coding/setup agents following `INSTALL_FOR_AI.md` MUST ask the user whether to keep the default **Uncensored mode (`λ=1.0`)** or install/launch in **Censored/Stock mode (`-Censored`, `λ=0.0`)**.

```powershell
# 1. Machine-readable 0-GPU-Load PC diagnostic JSON (includes auto_selection.refusal & rvec_ok)
cmd.exe /c Check-My-PC.bat -Json

# 2. Offline dry-run simulation across all 5 VRAM tiers, 3 architectures, and refusal modes
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 8  -SimRamGb 16 -SimComputeCap 8.6
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 12 -SimRamGb 32 -SimComputeCap 8.9
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 16 -SimRamGb 32 -SimComputeCap 12.0
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 24 -SimRamGb 64 -SimComputeCap 8.9 -Censored
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 32 -SimRamGb 64 -SimComputeCap 12.0 -RefusalLam 1.2

# 3. Full SHA-256 preflight (including 30.9 GiB model weights) & non-blocking live smoke checks
cmd.exe /c Start-SAKPUNG-Qwen4.bat -CheckFiles -Preflight
cmd.exe /c Start-SAKPUNG-Qwen4.bat -Smoke
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DirectWorker -Smoke
```

- **Safety guarantees**: `lowbit=0` and `SAKPUNG_S22_ROUND_STATS=0` are locked by default. `.bat` launchers never invoke `-EncodedCommand` (avoiding Windows Defender AMSI false positives) and automatically skip `pause` and interactive refusal prompts when invoked from non-interactive shells, `-Smoke`, `-DryRun`, or `-NoAskRefusal`.
- **`cublas64_12.dll` auto-discovery**: The launcher automatically searches `bin\`, `.venv`, CUDA `12.x`, Ollama, LM Studio, and system Python directories. On a completely clean PC without CUDA 12, run `pip install nvidia-cublas-cu12` inside `.venv` or install the NVIDIA CUDA 12.8 Runtime.

---

## 한국어 원터치 가이드

### 1단계 · 압축 풀기 & 내 PC 자동 진단 (`Check-My-PC.bat`)
1. [v0.4.1 릴리즈](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1)에서 **`SAKPUNG-Qwen4-AllRTX-OneTouch.zip`** (`88,936,076 B`, `50`개 파일)과 **`.sha256`** 파일을 받아 압축을 풉니다. (한글·공백 경로 지원, 이모지 경로는 Windows ANSI 호환성을 위해 자동 차단)
2. **`Check-My-PC.bat`**을 더블클릭하면 GPU 메모리를 전혀 쓰지 않고(0-GPU-Load) 내 GPU 세대(`RTX 30 / 40 / 50`), 자동 선택 워커(`sm_86 / sm_89 / sm_120a`), 5단계 자동 컨텍스트(`8GB:96K / 12GB:128K / 16GB:256K / 24GB:512K / 32GB:1M`), RAM/NVMe 모드, 무검열 모드(`auto_selection.refusal` 및 `rvec_ok`), `cublas64_12.dll` 탐색 결과, 모델 파일 상태를 바로 보여줍니다.

### 2단계 · 필수 `PLE4` 모델 파일 6개 받기 (`약 30.9 GiB`)
모델 가중치는 ZIP에 포함되지 않으며 기존 Hugging Face `v0.4.0` 가중치와 100% 동일합니다. `.\models` 폴더에 아래 6개 파일만 받으세요(`qwen4.ple8`과 같은 폴더에 섞어 두지 마세요):

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir .\models
```

### 3단계 · 원터치 실행 (`Start-SAKPUNG-Qwen4.bat`) & 기본 무검열(`λ=1.0`) / 검열·순정(`λ=0.0`) 선택
- **`v0.4.1` 기본 무검열(`Uncensored λ=1.0`) + 선택형 검열·순정(`Censored·Stock λ=0.0`)**:
  - 표준 Refusal 방향 벡터 `runtime\qwen4_refusal_vec_v2.rvec` (`327,704 B`, `RVEC v1`, `40×2048`, 레이어 `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`)이 기본 동봉되어 **`λ=1.0` 무검열 모드가 기본값**으로 동작합니다.
  - 대화형 첫 실행 시 딱 한 번 **`[1] Uncensored λ=1.0 (Default)` / `[2] Censored·Stock λ=0.0`**을 물어보고 선택한 값을 **`runtime\refusal-mode.json`**에 저장합니다. 언제든 해당 파일을 지우거나 `-Uncensored` / `-Censored` / `-RefusalLam <float>` / `-AskRefusalMode` 옵션으로 바꿀 수 있습니다. (비대화형 셸, `-Smoke`, `-DryRun`, `-NoAskRefusal`에서는 절대 입력 대기로 멈추지 않습니다.)
  - **AI 설치 에이전트 규율 (`INSTALL_FOR_AI.md`)**: AI 코딩/설치 에이전트가 실행할 때는 반드시 먼저 사용자에게 기본 무검열(`λ=1.0`)로 유지할지, 검열·순정(`-Censored`, `λ=0.0`)으로 설치·기동할지 물어보도록 규정되어 있습니다.
  - **Wide-Prefill(`>64` 토큰) C++/CUDA Refusal Ablation 수정**: `sm_120a` / `sm_89` / `sm_86` 3종 워커 모두 디코드/`S22` CUDA Graph 라운드뿐 아니라 `64`토큰 초과 wide-prefill 구간에서도 무검열 ablation을 정확히 적용합니다(**속도 손실 `0%`**; `-Censored` `λ=0.0` 순정 모드에서는 커널을 완전히 건너뛰어 `0-ULP` `p28` 해시 `960943dc5842bd73`을 보존).
  - HTTP `/health` 응답에 `"refusal_mode"`, `"refusal_lambda"`, `"refusal_clamp"`가 노출됩니다.
- **실행 모드**:
  - **Mode A (기본 · Python 준비 시)**: `http://127.0.0.1:18772/v1` OpenAI 호환 API 서버 기동 (`/v1/chat/completions`, `/v1/models`, `/health`)
  - **Mode B (Python 미설치 또는 `-DirectWorker`)**: Python 없이 C++/CUDA 네이티브 워커 직접 실행
- **4-Tier 무손실 `STRATA` (`FMT_NVFP4`, `lowbit=0`) & 5단계 자동 컨텍스트**:
  - `VRAM_PIN` / `VRAM_SWAP` / `HOST_RAM_COLD` (`>20 GB` RAM) / `NVME_SSD_MMAP_COLD` (`<=20 GB` RAM 자동 메모리 매핑)
  - **`8 GB → 96K (98,304)`**, **`12 GB → 128K (131,072)`**, **`16 GB → 256K (262,144)`**, **`24 GB → 512K (524,288)`**, **`32 GB → 1M (1,048,576)`** (`256K` 초과는 Progressive Dynamic NTK RoPE 자동 적용).
- **실측 속도 요약 (`lowbit=0`)**:
  - **실물 카드 실측 (`v0.4.1` A/B)**:
    - 실물 **RTX 5080 (`16 GB`, `sm_120a`, `STRATA 16GB`, `256K`)**: 기본 무검열 `λ=1.0` **`348.9 tok/s`** (`p28` 해시 `87f5a8dc9bcf62e7`) · 순정 `λ=0.0` **`344.3 tok/s`** (`v0.4.0–v0.4.1` 구간 `342.0–348.9 tok/s`, 순정 해시 `960943dc5842bd73`)
    - 실물 **RTX 4090 (`24 GB`, `sm_89`, `Full-VRAM 24GB`, `512K`)**: 기본 무검열 `λ=1.0` **`501.8 tok/s`** (`p28` 해시 `87f5a8dc9bcf62e7` — `sm_120a` RTX 5080과 100% 비트 동일!) · 순정 `λ=0.0` **`500.4 tok/s`** (순정 해시 `960943dc5842bd73`; `v0.3.0` 8종 평균 `626.3 tok/s`)
    - 실물 **RTX 5090 (`32 GB`, `400 W`, `sm_120a`)**: `v0.3.0` 8종 평균 **`1,106.0 tok/s`** (`v0.4.1` 자동 컨텍스트 `1M`)
  - **VRAM/RAM 상한 시뮬레이션 실측 (순정 해시 `960943dc5842bd73`)**: `sm_120a` `12 GB (128K)` **`270.2 tok/s`**, `8 GB (96K)` **`161.3–162.7 tok/s`**, `8 GB + 16 GB Low-RAM NVMe (96K)` **`91.9 tok/s`** · `sm_89` `16 GB (mix24)` **`365.9 tok/s`**, `12 GB` **`254.6 tok/s`**, `8 GB` **`137.0 tok/s`**
- 콘솔에서 `Ctrl + C`를 누르면 VRAM을 깨끗이 해제하고 종료됩니다.
