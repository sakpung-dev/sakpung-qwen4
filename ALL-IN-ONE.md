# SAKPUNG Qwen4-35B-A3B · All-RTX All-in-One (`v0.4.3` — Linux x86_64 & Windows x64)

**Unified NVIDIA RTX 30 / 40 / 50 (`8 GB – 32 GB VRAM`) · NEW Linux x86_64 Package (`sm_86` / `sm_89` / `sm_120a`, incl. RTX 4070 Ti 12 GB) + Unchanged Windows x64 All-in-One ZIP · Default Uncensored (`λ=1.0`) + Optional Stock (`--censored` / `-Censored`, `λ=0.0`) · 100% Lossless `FMT_NVFP4` (`lowbit=0`)**

- **Linux x86_64 Package (`v0.4.3` New)**: [`SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.3/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz) (`92,171,991 B`, `44` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.3/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz.sha256)
  - SHA-256: `e7273d1b690563534c9267b68f7bfa60b7b2b932857e8aedba7a455728d225b4`
  - **Linux Verification Status**: x64 ELF 빌드(`sm_86` · `sm_89` · `sm_120a`, static `libstdc++`/`libgcc`)·C++ CPU 단위 테스트·오프라인 5티어 Dry-Run 검증 완료, **실물 RTX 30/40/50 리눅스 GPU(RTX 4070 Ti 12 GB 등) 베타 제보 환영**!
- **Windows x64 All-in-One ZIP (100% Identical to `v0.4.2`)**: [`SAKPUNG-Qwen4-AllRTX-AllInOne.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.3/SAKPUNG-Qwen4-AllRTX-AllInOne.zip) (`88,945,498 B`, `50` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.3/SAKPUNG-Qwen4-AllRTX-AllInOne.zip.sha256)
  - SHA-256: `18a685cf2ac497eb70635bb470d4a4dc43756a5d0e7328318b742137a854fdab`
- **Bundled Refusal Vector (`runtime/qwen4_refusal_vec_v2.rvec`)**: `327,704 B` (`RVEC v1`, `40×2048`, layers `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`)
- **Release & Archives**: [Release `v0.4.3`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.3) · [`v0.4.2`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.2) · [`v0.4.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1) · [`v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0) · [`v0.4.0-preview.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1) · [`v0.3.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)

---

## Linux x86_64 3-Step Quickstart (`RTX 30 / 40 / 50` · incl. `RTX 4070 Ti 12 GB`)

> **리눅스 검증 상태**: Linux x86_64 ELF 워커 3종(`sm_86`, `sm_89`, `sm_120a`)은 Ubuntu 24.04 + CUDA 12.8에서 빌드 및 C++ CPU 단위 테스트(8/8 PASS)·오프라인 5티어 Dry-Run·패키지 무결성 검증을 완료했습니다. 실물 리눅스 RTX GPU(RTX 4070 Ti 12 GB 등) 환경에서의 베타 실행 제보를 환영합니다.

### Step 1 — Verify Archive, Extract to Internal NVMe/SATA SSD (`>= 45 GB` Free) & Diagnose
```bash
sha256sum -c SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz.sha256
mkdir -p ~/sakpung-qwen4
tar -xzf SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz -C ~/sakpung-qwen4
cd ~/sakpung-qwen4
sha256sum -c SHA256SUMS.txt
./check-my-pc.sh
```
- `./check-my-pc.sh --json` inspects `nvidia-smi`, auto-selected ELF worker (`bin/sakpung_q4_worker_sm89` for RTX 4070 Ti 12 GB), 5-tier auto-context (`128K` on 12 GB), `/proc/meminfo` RAM tier, `lsblk`/mount storage warning (USB/HDD/NFS/SMB — warning-only), `libcublas.so.12`, Python, refusal mode (`rvec_ok`), and `models/` with **zero GPU memory allocation**.

### Step 2 — Setup `.venv` (incl. `nvidia-cublas-cu12`) & Download the 6 Required `PLE4` Model Files (`~30.9 GiB`)
```bash
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
./.venv/bin/hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir ./models
```
- `requirements.txt` installs `nvidia-cublas-cu12`, so `libcublas.so.12` / `libcublasLt.so.12` are automatically discovered even if no system CUDA 12.8 toolkit is installed (only the NVIDIA Linux driver is required).

### Step 3 — Zero-Flag Launch!
```bash
# Quick offline preview for RTX 4070 Ti 12 GB (works even without GPU attached)
./start-sakpung-qwen4.sh --dry-run --sim-vram-gb 12 --sim-ram-gb 32 --sim-compute-cap 8.9

# One-shot live smoke test (chat + JSON schema + /health refusal check)
./start-sakpung-qwen4.sh --smoke

# OpenAI-compatible HTTP server at http://127.0.0.1:18772/v1 (Default Uncensored λ=1.0)
./start-sakpung-qwen4.sh

# Pure Stock / Censored mode (λ=0.0) or custom λ or Direct Native Worker
./start-sakpung-qwen4.sh --censored
./start-sakpung-qwen4.sh --refusal-lam 1.2
./start-sakpung-qwen4.sh --direct-worker
```

---

## Windows x64 3-Step Quickstart (Unchanged `v0.4.2` Binary)

All Windows x64 files in `SAKPUNG-Qwen4-AllRTX-AllInOne.zip` (`88,945,498 B`, SHA-256 `18a685cf2ac497eb70635bb470d4a4dc43756a5d0e7328318b742137a854fdab`) are **100% bit-identical** to `v0.4.2` (existing Windows `v0.4.2` users do not need to re-download).

```powershell
$zip = 'SAKPUNG-Qwen4-AllRTX-AllInOne.zip'
$expected = ((Get-Content -LiteralPath "$zip.sha256" -Raw) -split '\s+')[0]
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) { throw 'ZIP checksum mismatch' }
Expand-Archive -LiteralPath $zip -DestinationPath C:\SAKPUNG-Qwen4
Set-Location C:\SAKPUNG-Qwen4
.\Check-My-PC.bat
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir .\models
.\Start-SAKPUNG-Qwen4.bat
```

---

## 6 Required `PLE4` Model Files (`~30.9 GiB`, Unchanged on Hugging Face)

| File | Size | SHA-256 | Role |
|---|---:|---|---|
| `qwen4-35b-a3b-nvfp4.sakp` | `19.73 GiB` | `83d0262bc86392f693e34053e1fcf2344293b93de8988a9c59b36730e0d37c3b` | 100% lossless `NVFP4` routed-MoE model |
| `qwen4.ple4` | `10.73 GiB` | `ecb72689d71dacbe57d1bf027e8b5fb59538e98f639edde15822a7fe62d47517` | 4-bit symmetric `PLE4-S32` Engram table |
| `drafter-a5.sakp` | `401.0 MiB` | `68585f9512a5457ea530ac7e68ff8d788906765dfb34f41f416596a660c7ae7c` | DFlash-2 A5 speculative drafter |
| `tokenizer.json` | `19.1 MiB` | `87a7830d63fcf43bf241c3c5242e96e62dd3fdc29224ca26fed8ea333db72de4` | Tokenizer |
| `sakpung-qwen4-40x256.prof` | `40 KiB` | `a7b7df0ed68b8fc3f3c3223bd328050f469f8c54a33c85c4069a857a21520630` | `40×256` hot-expert priority profile |
| `cjk-ban-mask.bin` | `30 KiB` | `97d9852c297341e997687b8f062ff034e9275fff68dcaa19d8cf1d527fd7ad00` | Optional CJK suppression mask |

---

## VRAM-Based 5-Tier Auto-Context (Freely Overrideable) & Measured Hardware Benchmarks (`lowbit=0`)

Every tier's context length is freely overrideable anytime via `--max-ctx <tokens>` / `-MaxCtx <tokens>` / `--max-context <tokens>`:

| VRAM Tier | Representative GPUs | Memory Mode | Default Auto-Context | Hybrid Hot-VRAM / Lazy-Pinned KV & RoPE |
|---:|---|---|---|---|
| **`8 GB`** *(incl. `10 GB`)* | RTX 5060 / 4060 / 3070 / 3060 Ti (`8 GB`), RTX 3080 (`10 GB`) | `4-Tier 8GB` | **`96K` (`98,304`)** | Hot VRAM `8K (45 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`12 GB`** | **RTX 4070 Ti** / RTX 5070 / 4070 / 3080 Ti / 3060 (`12 GB`) | `4-Tier 12GB` | **`128K` (`131,072`)** | Hot VRAM `16K (90 MiB)` + Lazy Pinned Spill · Native RoPE |
| **`16 GB`** | RTX 5080 / 5070 Ti / 4080 / 4070 Ti Super / 4060 Ti (`16 GB`) | `4-Tier 16GB` | **`256K` (`262,144`)** | Blackwell (`sm_120a`): Hot VRAM `64K` (`256` pages) + `[DB-TILES]` 1024-row + `REQ2` Reuse · Ada/Ampere: Hot `16K` · Native RoPE |
| **`24 GB`** | RTX 4090 / RTX 3090 (`24 GB` stock) | `Full-VRAM 24GB` | **`512K` (`524,288`)** | Hot VRAM `128K (720 MiB)` + Lazy Pinned Spill · Progressive Dynamic NTK (`>256K`) |
| **`32 GB`** | RTX 5090 (`32 GB`) | `Full-VRAM 32GB+` | **`1M` (`1,048,576`)** | Pure VRAM `5,760 MiB` · Progressive Dynamic NTK (`>256K`) |

- **Windows Physical GPU Benchmarks (`lowbit=0`)**:
  - **RTX 5080 (`16 GB`, `v0.4.2` live `35K` agent harness)**: Turn 1 Cold **`30.2s` (`~1,156 tok/s`)**, Turn 2 Cached **`0.14s` (`100%` reuse)**, Cindy live chat **`0.15s` TTFT / `306.5 tok/s`**, concurrent title **`461.5 tok/s`**, **zero `503` timeouts**; `v0.4.1` baseline **`348.9 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`344.3 tok/s`** (`λ=0.0`, `960943dc5842bd73`, `53.2 ms`, `96.0%` hit).
  - **RTX 5090 (`32 GB`, `400 W` min limit, peak `410.8 W`)**: **`1,105.4 tok/s`** (`C=8 1,679.8`, `C=16 2,413.4`).
  - **RTX 4090 (`24 GB` stock, `300 W` min limit, avg `272.1 W`, peak `300.9 W`)**: 8-cat **`626.3 tok/s`**, `512K p28` **`501.8 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`500.4 tok/s`** (`λ=0.0`, `960943dc5842bd73`); 50-turn Korean hard topic-switching (`9,264` tok): Turn 2–50 median TTFT **`432.4 ms`**, mean **`628.4 tok/s`**, **`49/50`** accuracy (RTX 5080 `13,324` tok: **`397.2 tok/s`**, **`30/30`** zero-bleed/zero-loop; `max_tokens >= 512` recommended for verbose tables).
  - **Simulated VRAM caps (`lowbit=0`, stock `960943dc5842bd73`)**: `sm_89` `12 GB` **`254.6 tok/s`** (`sm_120a` `12 GB` **`270.2 tok/s`**) · `sm_89` `8 GB` **`137.0 tok/s`** (`sm_120a` `8 GB` **`161.3–162.7 tok/s`**, `16 GB` Low-RAM NVMe **`91.9 tok/s`**).

---

## 한국어 올인원 가이드 (`v0.4.3` — Linux x86_64 신규 + Windows x64)

- **Linux x86_64 사용자 (`RTX 4070 Ti 12 GB` · RTX 30/40/50)**: [v0.4.3 릴리즈](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.3)에서 **`SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz`** (`92,171,991 B`, `44`개 파일, SHA-256 `e7273d1b690563534c9267b68f7bfa60b7b2b932857e8aedba7a455728d225b4`)를 내장 NVMe/SATA SSD(`>= 45 GB` 여유)에 압축 해제하고 `sha256sum -c SHA256SUMS.txt` → `./check-my-pc.sh` → `./start-sakpung-qwen4.sh` 3단계로 실행합니다. (**x64 ELF 빌드·CPU/오프라인 검증 완료, 실물 RTX 30/40/50 리눅스 GPU 베타 제보 환영**!)
- **Windows x64 사용자**: `SAKPUNG-Qwen4-AllRTX-AllInOne.zip` (`88,945,498 B`, SHA-256 `18a685cf2ac497eb70635bb470d4a4dc43756a5d0e7328318b742137a854fdab`)은 `v0.4.2`와 **100% 바이트 동일**합니다. 기존 Windows `v0.4.2` 사용자는 다시 받을 필요가 없으며, 신규 사용자는 압축 해제 → `Check-My-PC.bat` → `Start-SAKPUNG-Qwen4.bat`로 실행합니다.
- **공통 기본값**: 기본 무검열(`λ=1.0`, `runtime/qwen4_refusal_vec_v2.rvec`, `runtime/refusal-mode.json` 저장, `--censored` / `-Censored` / `--uncensored` / `-Uncensored` / `--refusal-lam` / `-RefusalLam`으로 언제든 전환), 5단계 자동 컨텍스트(`8GB:96K ~ 32GB:1M`, `--max-ctx` / `-MaxCtx` / `--max-context`로 자유 교체 가능), USB/HDD/네트워크 저장장치 자동 경고 가드, AI 설치 에이전트 플레이북(`INSTALL_FOR_AI.md`)이 Windows/Linux 모두 동일하게 적용됩니다.
