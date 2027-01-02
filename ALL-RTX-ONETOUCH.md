# SAKPUNG Qwen4-35B-A3B · All-RTX OneTouch (`v0.4.0`)

**One unified Windows x64 ZIP for NVIDIA RTX 30 / 40 / 50 (`8 GB – 32 GB VRAM`) · Zero-Flag Launch · 100% Lossless `FMT_NVFP4` (`lowbit=0`)**

Download [`SAKPUNG-Qwen4-AllRTX-OneTouch.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.0/SAKPUNG-Qwen4-AllRTX-OneTouch.zip) (`88,629,047 B`) and its [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.0/SAKPUNG-Qwen4-AllRTX-OneTouch.zip.sha256) from [Release `v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0). Unzip it anywhere (Korean & spaces in paths supported; non-BMP emoji blocked for Windows ANSI `fopen()` safety), place the 6 required `PLE4` model files in `.\models`, and double-click **`Start-SAKPUNG-Qwen4.bat`**.

- **SHA-256 (`SAKPUNG-Qwen4-AllRTX-OneTouch.zip`)**: `3d4fa312902b68b9b2e1d81152e5315e41d57d8155ae90f7ef3fdb95ed9f7fea`
- **한국어 안내**: 아래 [한국어 원터치 가이드](#한국어-원터치-가이드)와 AI 에이전트용 결정론적 CLI 섹션을 참고하세요.

---

## What Is Bundled Inside One ZIP

- **Zero-flag launchers**: `Check-My-PC.bat` (0-GPU-Load hardware & environment diagnostic, `-Json` supported) and `Start-SAKPUNG-Qwen4.bat` (**Mode A**: OpenAI-compatible HTTP server at `http://127.0.0.1:18772/v1`; **Mode B**: automatic Zero-Python Direct Native C++/CUDA Worker fallback when Python is absent or `-DirectWorker` is passed).
- **3 compiled CUDA architectures**:
  - `bin\sakpung_q4_worker_sm120a.exe` — **RTX 50 Series** (`sm_120a`, Compute Capability `>= 12.0`: RTX 5060 / 5070 / 5070 Ti / 5080 / 5090)
  - `bin\sakpung_q4_worker_sm89.exe` — **RTX 40 Series** (`sm_89`, Compute Capability `8.9 – 11.x`: RTX 4060 / 4060 Ti / 4070 / 4070 Ti / 4080 / 4090)
  - `bin\sakpung_q4_worker_sm86.exe` — **RTX 30 Series** (`sm_86`, Compute Capability `8.0 – 8.8`: RTX 3060 / 3060 Ti / 3070 / 3080 / 3080 Ti / 3090)
- **Bundled runtime assets**: `bin\cold_ahead_table.bin` (`21.2 MB`) and Microsoft Visual C++ 14.44 CRT redistributable DLLs (`vcruntime140.dll`, `vcruntime140_1.dll`, `msvcp140.dll`, `msvcp140_atomic_wait.dll`) — no separate VC++ installer needed.
- **4-Tier Lossless `STRATA` (`FMT_NVFP4`, `lowbit=0`)**: Automatically manages `VRAM_PIN` → `VRAM_SWAP` → `HOST_RAM_COLD` (`>20 GB` RAM) → `NVME_SSD_MMAP_COLD` (`<=20 GB` RAM) with zero quality degradation (`0-ULP` parity, `p28` hash `960943dc5842bd73`).

---

## English Quickstart (3 Steps)

### Step 1 — Verify ZIP, Extract & Run `Check-My-PC.bat`

```powershell
$zip = 'SAKPUNG-Qwen4-AllRTX-OneTouch.zip'
$expected = ((Get-Content -LiteralPath "$zip.sha256" -Raw) -split '\s+')[0]
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) { throw 'ZIP checksum mismatch' }
Expand-Archive -LiteralPath $zip -DestinationPath .\sakpung-qwen4-v040
Set-Location .\sakpung-qwen4-v040
.\Check-My-PC.bat
```

`Check-My-PC.bat` inspects your GPU generation, chosen worker binary, auto VRAM tier, auto context tier, RAM mode, CUDA `cublas64_12.dll` auto-discovery, Python availability, and model folder **without allocating GPU VRAM** (0-GPU-Load).

### Step 2 — Download Only the 6 Required `PLE4` Model Files (`~30.9 GiB`)

Keep `qwen4.ple4` in a `PLE4`-only directory (do **not** place `qwen4.ple8` in the same folder).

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
# Quick one-shot smoke test (chat + JSON schema check on temporary port, then clean exit)
.\Start-SAKPUNG-Qwen4.bat -Smoke

# Mode A — OpenAI-compatible HTTP server at http://127.0.0.1:18772/v1
.\Start-SAKPUNG-Qwen4.bat

# Mode B — Zero-Python Direct Native Worker (also selected automatically if Python is not installed)
.\Start-SAKPUNG-Qwen4.bat -DirectWorker

# Optional overrides
.\Start-SAKPUNG-Qwen4.bat -ModelDir "D:\Models\qwen4-ple4" -Port 18772 -MaxCtx 524288
```

Point any OpenAI-compatible client (Open WebUI, Cherry Studio, Cursor, Cline, Python `openai` SDK) to **`http://127.0.0.1:18772/v1`** (binds strictly to loopback `127.0.0.1`). Press `Ctrl+C` to cleanly release VRAM and exit.

---

## 5-Tier Auto-Context & Hybrid KV + Dynamic NTK RoPE

Zero flags required: `strata_autodetect.py` selects the worker architecture, 4-Tier `STRATA` memory budget, RAM/NVMe tier, and default context length automatically:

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

Every `v0.4.0` run below uses **100% lossless `FMT_NVFP4` (`lowbit=0`)** and reproduces the exact deterministic `p28` output hash **`960943dc5842bd73`**. Physical card measurements and simulated VRAM-cap measurements are explicitly separated:

### A. Physical GPU Measurements

| GPU & Architecture | Release / Mode | Context | Measured Decode Speed | Verification |
|---|---|---:|---:|---|
| **RTX 5090 (`32 GB`, `400 W`, `sm_120a`)** | `v0.3.0` Full VRAM (`0%` offload, `8`-cat embedded defaults) | `16K`–`256K` (`v0.4.0` auto `1M`) | **`1,106.0 tok/s`** | Physical card verified (`1,105.4` baseline) |
| **RTX 4090 (`24 GB`, `300 W`, `sm_89`)** | `v0.3.0` `8`-cat mean / `v0.4.0` `p28` at `512K` | `512K` (`v0.4.0` auto) | **`626.3 tok/s`** *(8-cat)* · **`500.2 tok/s`** *(`p28` `512K`)* | Physical card verified (`p28` hash `960943dc5842bd73`) |
| **RTX 5080 (`16 GB`, `sm_120a`)** | `v0.4.0` `STRATA 16GB` (`lowbit=0`) | **`256K`** | **`342.0 – 348.1 tok/s`** | Physical card verified (`p28` hash `960943dc5842bd73`) |

### B. Simulated VRAM-Cap & Low-RAM Measurements (`lowbit=0`, `p28` hash `960943dc5842bd73`)

Measured by enforcing strict per-tier VRAM / host-RAM ceilings on Blackwell (`sm_120a`) and Ada (`sm_89`) hardware to validate `STRATA` tier behavior before community physical-card reports:

| Architecture & Simulated Ceiling | Tier / Mode | Context | Measured Decode Speed | Parity |
|---|---|---:|---:|---|
| **`sm_120a` · Simulated `12 GB` VRAM** | `STRATA 12GB` (`HOST_RAM_COLD`) | **`128K`** | **`270.2 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_120a` · Simulated `8 GB` VRAM** | `STRATA 8GB` (`HOST_RAM_COLD`) | **`96K`** | **`161.3 – 162.7 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_120a` · Simulated `8 GB` VRAM + `16 GB` Low-RAM** | `STRATA 8GB` + Tier 4 **`NVME_SSD_MMAP_COLD`** | **`96K`** | **`91.9 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `16 GB` VRAM** | `STRATA 16GB` (`mix24`) | **`256K`** | **`365.9 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `12 GB` VRAM** | `STRATA 12GB` | **`128K`** | **`254.6 tok/s`** | `p28` hash `960943dc5842bd73` |
| **`sm_89` · Simulated `8 GB` VRAM** | `STRATA 8GB` | **`96K`** | **`137.0 tok/s`** | `p28` hash `960943dc5842bd73` |

> **RTX 30 Series (`sm_86`) note**: `bin\sakpung_q4_worker_sm86.exe` is natively built and bundled in the ZIP with automatic Compute Capability `8.0–8.8` selection; live physical-card benchmarks from community RTX 3060 / 3070 / 3080 / 3090 owners are welcome.

---

## Deterministic CLI & AI-Agent Automation

```powershell
# 1. Machine-readable 0-GPU-Load PC diagnostic JSON
cmd.exe /c Check-My-PC.bat -Json

# 2. Offline dry-run simulation across all 5 VRAM tiers & 3 architectures
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 8  -SimRamGb 16 -SimComputeCap 8.6
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 12 -SimRamGb 32 -SimComputeCap 8.9
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 16 -SimRamGb 32 -SimComputeCap 12.0
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 24 -SimRamGb 64 -SimComputeCap 8.9
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DryRun -SimVramGb 32 -SimRamGb 64 -SimComputeCap 12.0

# 3. Full SHA-256 preflight (including 30.9 GiB model weights) & live smoke checks
cmd.exe /c Start-SAKPUNG-Qwen4.bat -CheckFiles -Preflight
cmd.exe /c Start-SAKPUNG-Qwen4.bat -Smoke
cmd.exe /c Start-SAKPUNG-Qwen4.bat -DirectWorker -Smoke
```

- **Safety guarantees**: `lowbit=0` and `SAKPUNG_S22_ROUND_STATS=0` are locked by default. `.bat` launchers never invoke `-EncodedCommand` (avoiding Windows Defender AMSI false positives) and automatically skip `pause` when invoked from terminals/SSH rather than `explorer.exe`.
- **`cublas64_12.dll` auto-discovery**: The launcher automatically searches `bin\`, `.venv`, CUDA `12.x`, Ollama, LM Studio, and system Python directories. On a completely clean PC without CUDA 12, run `pip install nvidia-cublas-cu12` inside `.venv` or install the NVIDIA CUDA 12.8 Runtime.

---

## 한국어 원터치 가이드

### 1단계 · 압축 풀기 & 내 PC 자동 진단 (`Check-My-PC.bat`)
1. [v0.4.0 릴리즈](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0)에서 **`SAKPUNG-Qwen4-AllRTX-OneTouch.zip`** (`88,629,047 B`)과 **`.sha256`** 파일을 받아 압축을 풉니다. (한글·공백 경로 지원, 이모지 경로는 Windows ANSI 호환성을 위해 자동 차단)
2. **`Check-My-PC.bat`**을 더블클릭하면 GPU 메모리를 전혀 쓰지 않고(0-GPU-Load) 내 GPU 세대(`RTX 30 / 40 / 50`), 자동 선택 워커(`sm_86 / sm_89 / sm_120a`), 5단계 자동 컨텍스트(`8GB:96K / 12GB:128K / 16GB:256K / 24GB:512K / 32GB:1M`), RAM/NVMe 모드, `cublas64_12.dll` 탐색 결과, 모델 파일 상태를 바로 보여줍니다.

### 2단계 · 필수 `PLE4` 모델 파일 6개 받기 (`약 30.9 GiB`)
모델 가중치는 ZIP에 포함되지 않으므로 `.\models` 폴더에 아래 6개 파일만 받으세요(`qwen4.ple8`과 같은 폴더에 섞어 두지 마세요):

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir .\models
```

### 3단계 · 원터치 실행 (`Start-SAKPUNG-Qwen4.bat`)
- **`Start-SAKPUNG-Qwen4.bat`**을 더블클릭하면 옵션 입력 없이 바로 실행됩니다.
  - **Mode A (기본 · Python 준비 시)**: `http://127.0.0.1:18772/v1` OpenAI 호환 API 서버 기동 (`/v1/chat/completions`, `/v1/models`, `/health`)
  - **Mode B (Python 미설치 또는 `-DirectWorker`)**: Python 없이 C++/CUDA 네이티브 워커 직접 실행
- **4-Tier 무손실 `STRATA` (`FMT_NVFP4`, `lowbit=0`)**:
  - `VRAM_PIN` / `VRAM_SWAP` / `HOST_RAM_COLD` (`>20 GB` RAM) / `NVME_SSD_MMAP_COLD` (`<=20 GB` RAM 자동 메모리 매핑)
  - 5단계 자동 컨텍스트: **`8 GB → 96K (98,304)`**, **`12 GB → 128K (131,072)`**, **`16 GB → 256K (262,144)`**, **`24 GB → 512K (524,288)`**, **`32 GB → 1M (1,048,576)`** (`256K` 초과는 Progressive Dynamic NTK RoPE 자동 적용, `8–24 GB`는 Hot-VRAM + Lazy-Pinned KV 하이브리드 페이징으로 단문·중문 속도 손실 없음).
- **실측 속도 요약 (`p28` 출력 해시 `960943dc5842bd73` 전 구간 일치)**:
  - **실물 카드 실측**: `v0.3.0` RTX 5090 `1,106.0 tok/s` / RTX 4090 `626.3 tok/s` (`8`-cat) · `v0.4.0` RTX 4090 `512K` `p28` **`500.2 tok/s`** · `v0.4.0` 실물 RTX 5080 `16 GB` `256K` **`342.0–348.1 tok/s`**
  - **VRAM/RAM 상한 시뮬레이션 실측**: `sm_120a` `12 GB (128K)` **`270.2 tok/s`**, `8 GB (96K)` **`161.3–162.7 tok/s`**, `8 GB + 16 GB Low-RAM NVMe (96K)` **`91.9 tok/s`** · `sm_89` `16 GB (mix24)` **`365.9 tok/s`**, `12 GB` **`254.6 tok/s`**, `8 GB` **`137.0 tok/s`**
- 콘솔에서 `Ctrl + C`를 누르면 VRAM을 깨끗이 해제하고 종료됩니다.
