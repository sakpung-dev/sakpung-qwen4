# SAKPUNG Qwen4-35B-A3B · All-RTX All-in-One (`v0.4.5` — Windows x64 & Linux x86_64)

**Unified NVIDIA RTX 30 / 40 / 50 (`8 GB – 32 GB VRAM`) · `v0.4.5` Guaranteed OOM Prevention (`8,192 MiB` Cold-Pin Cap + Commit Margin + Auto-Shrink Retry) & Experimental `-OffloadProfile hybrid` for VRAM 8 GB + RAM 32 GB (and 8/12 GB + ≤36/44 GB RAM) Systems · `52 KB` Dual-Overlay Windows Patch ZIP (`v0.4.3`/`v0.4.4 → v0.4.5`) · Verified Linux Physical GPU Run (`RTX 4070 Ti SUPER 16GB`: `190.55 tok/s` avg / `213.7` steady / `code 268.3 tok/s` / `117.0 ms` TTFT) · Default Uncensored (`λ=1.0`) + Optional Stock (`--censored` / `-Censored`, `λ=0.0`) · 100% Lossless `FMT_NVFP4` (`lowbit=0`)**

- **Windows x64 All-in-One ZIP (`v0.4.5`)**: [`SAKPUNG-Qwen4-AllRTX-AllInOne.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.5/SAKPUNG-Qwen4-AllRTX-AllInOne.zip) (`88,956,071 B`, `50` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.5/SAKPUNG-Qwen4-AllRTX-AllInOne.zip.sha256)
  - SHA-256: `2ed22973dd2d9bf92b3085151db8770a0849e9672b6f26449ce7b12332bc7e7c`
- **Windows x64 Lightweight Patch ZIP (`v0.4.3`/`v0.4.4 → v0.4.5`, `~52 KB`)**: [`SAKPUNG-Qwen4-v044-to-v045-Win-Patch.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.5/SAKPUNG-Qwen4-v044-to-v045-Win-Patch.zip) (`52,086 B`, `6` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.5/SAKPUNG-Qwen4-v044-to-v045-Win-Patch.zip.sha256)
  - SHA-256: `117af0b9d7d2a7d18b98eed4ab1ec1fec4db5f4ffc5bcd5882b0c65c7d23fd2f`
  - Overlays cleanly onto **both `v0.4.3` and `v0.4.4`** Windows folders (updates only the 6 scripts/docs + `SHA256SUMS.txt` while preserving `models\` `30.9 GiB`, `runtime\refusal-mode.json`, and all native `.exe`/`.dll`/`.rvec`/`.bin` files 100% untouched).
- **Linux x86_64 Package (`v0.4.5`)**: [`SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.5/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz) (`92,179,510 B`, `44` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.5/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz.sha256)
  - SHA-256: `8ba1aa97bfc2f8bf05ac7c91a3ca68d577e7b40499e2b8ccea282462c942c85b`
  - **Linux Physical GPU Verified (`v0.4.3`, `RTX 4070 Ti SUPER 16GB`, `sm_89`)**: **`190.55 tok/s` avg** / **`213.7 tok/s` steady** / **code `268.3 tok/s`** / **`117.0 ms` TTFT** (static `libstdc++`/`libgcc` ELF workers `sm_86`, `sm_89`, `sm_120a`).
- **Bundled Refusal Vector (`runtime/qwen4_refusal_vec_v2.rvec`)**: `327,704 B` (`RVEC v1`, `40×2048`, layers `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`)
- **Release & Archives**: [Release `v0.4.5`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.5) · [`v0.4.4`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.4) · [`v0.4.3`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.3) · [`v0.4.2`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.2) · [`v0.4.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1) · [`v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0) · [`v0.4.0-preview.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1) · [`v0.3.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)

---

## What's New in `v0.4.5` — Guaranteed OOM Prevention & Experimental `-OffloadProfile hybrid`

1. **Guaranteed Host RAM / Commit OOM Prevention (`8,192 MiB` Cap + Commit Margin + Auto-Shrink Retry)**:
   - On `8 GB` / `12 GB` VRAM + `≤36 GiB` RAM + `PLE io=direct` systems (e.g., `VRAM 8 GB + RAM 32 GB`), `resolve_cold_pin_mib()` computes `min(total_ram // 3, requested (default 8192, max 12288), avail_ram - 12288, windows_commit_room - 12288)` floored to `256 MiB`, normalizes away conflicting `SAKPUNG_MAX_PINNED_MIB`, and sets `SAKPUNG_COLD_PIN_MAX_MIB` (never emitting `0`, which means unlimited in C++).
   - If the worker still encounters a confirmed startup host OOM (`cpu_cold_out_h: out of memory` / `cudaHostAlloc`), `serve_qwen4.py` automatically terminates the failed child and retries strictly downward (`8192 → 6144 → 4096 → 2048 MiB`). Non-OOM errors and already-ready servers are never retried.
2. **Experimental `-OffloadProfile hybrid` / `--offload-profile hybrid`**:
   - Default remains `doorbell` (proven safe path). Opt into `-OffloadProfile hybrid` (`--offload-profile hybrid`) to test LFU promotion + GPU staging (`SAKPUNG_NVFP4_HYBRID_CPU=1`, `FAT_ROWS=2`, `PROMOTE=1`, `PROMO_BUDGET=2`, `EXPERT_STAGE_SLOTS=16`, default `CPU_THREADS=4`) using the already-compiled binaries. Note: `hybrid` disables CUDA graph capture and adds per-layer D2H sync; run the 2-minute A/B matrix below before promoting.
3. **CLI Controls & `/health` Telemetry**:
   - New flags: `-ColdPinMiB` / `--cold-pin-mib`, `-OffloadProfile doorbell|hybrid` / `--offload-profile doorbell|hybrid`, `-CpuThreads` / `--cpu-threads`, `-PleNoBuffering` / `--ple-no-buffering` (also wired in DirectWorker mode via `--max-pinned-mib`).
   - `/health` `verification` exposes `cold_pin_max_mib`, `cold_pin_reason`, `offload_profile`, `cpu_threads`, `ple_no_buffering`, and `commit_room_mib`.
4. **Zero-Rebuild Bit-Identical Binaries & Model Weights**: All C++/CUDA workers (`.exe` & Linux ELF), `.rvec`, `cold_ahead_table.bin`, and all `30.9 GiB` Hugging Face weights remain **100% bit-identical**.

---

## 2-Minute A/B Test Matrix (`VRAM 8 GB + RAM 32 GB`)

| Axis | Windows PowerShell | Linux bash |
|---|---|---|
| **Offload Profile** | `.\Start-SAKPUNG-Qwen4.bat -OffloadProfile doorbell` vs `-OffloadProfile hybrid -CpuThreads 4` | `./start-sakpung-qwen4.sh --offload-profile doorbell` vs `--offload-profile hybrid --cpu-threads 4` |
| **Cold-Pin Cap** | `.\Start-SAKPUNG-Qwen4.bat -ColdPinMiB 8192` vs `-ColdPinMiB 5120` | `./start-sakpung-qwen4.sh --cold-pin-mib 8192` vs `--cold-pin-mib 5120` |
| **CPU Threads** | `.\Start-SAKPUNG-Qwen4.bat -OffloadProfile hybrid -CpuThreads 2` (`4` / `6`) | `./start-sakpung-qwen4.sh --offload-profile hybrid --cpu-threads 2` (`4` / `6`) |
| **PLE I/O / Buffering** | `.\Start-SAKPUNG-Qwen4.bat -PleNoBuffering` | `./start-sakpung-qwen4.sh --ple-io direct` vs `--ple-io ram` |

---

## Windows x64 Quick Upgrade (`v0.4.3` / `v0.4.4 → v0.4.5` Patch ZIP · `52 KB`)

Existing Windows `v0.4.3` or `v0.4.4` users can upgrade in seconds without re-downloading `88.9 MB` or touching `models\`:

```powershell
# Run inside your existing SAKPUNG-Qwen4 folder (models\ and runtime\refusal-mode.json stay untouched)
Expand-Archive -LiteralPath .\SAKPUNG-Qwen4-v044-to-v045-Win-Patch.zip -DestinationPath . -Force
.\Check-My-PC.bat
.\Start-SAKPUNG-Qwen4.bat
```

## Windows x64 Fresh Install (3-Step Quickstart)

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

## Linux x86_64 3-Step Quickstart (`RTX 30 / 40 / 50`)

```bash
sha256sum -c SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz.sha256
mkdir -p ~/sakpung-qwen4
tar -xzf SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz -C ~/sakpung-qwen4
cd ~/sakpung-qwen4
sha256sum -c SHA256SUMS.txt
./check-my-pc.sh
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
./.venv/bin/hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir ./models
./start-sakpung-qwen4.sh
```
- Offline preview for `VRAM 8 GB + RAM 32 GB`:
  `./start-sakpung-qwen4.sh --dry-run --sim-vram-gb 8 --sim-ram-gb 32 --sim-compute-cap 8.6 --cold-pin-mib 8192 --offload-profile hybrid --cpu-threads 4`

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

## VRAM-Based 5-Tier Auto-Context (Freely Overrideable) & OOM Guard (`lowbit=0`)

Every tier's context length is freely overrideable anytime via `--max-ctx <tokens>` / `-MaxCtx <tokens>` / `--max-context <tokens>`:

| VRAM Tier | Representative GPUs | Memory Mode | Default Auto-Context | Auto Memory Guard (`v0.4.5`) & KV / RoPE |
|---:|---|---|---|---|
| **`8 GB`** *(incl. `10 GB`)* | RTX 5060 / 4060 / 3070 / 3060 Ti (`8 GB`), RTX 3080 (`10 GB`) | `4-Tier 8GB` | **`96K` (`98,304`)** | **`≤44 GB RAM`: Auto `PLE io=direct` (`~10.7 GiB` freed)** · **`≤36 GiB RAM`: Auto `8,192 MiB` Cold-Pin Cap + Commit Margin + Auto-Shrink Retry** |
| **`12 GB`** | RTX 4070 Ti / RTX 5070 / 4070 / 3080 Ti / 3060 (`12 GB`) | `4-Tier 12GB` | **`128K` (`131,072`)** | **`≤44 GB RAM`: Auto `PLE io=direct`** · **`≤36 GiB RAM`: Auto `8,192 MiB` Cold-Pin Cap + Commit Margin + Auto-Shrink Retry** |
| **`16 GB`** | RTX 5080 / 5070 Ti / 4080 / 4070 Ti SUPER / 4060 Ti (`16 GB`) | `4-Tier 16GB` | **`256K` (`262,144`)** | `≤20 GB RAM`: `direct (128 MiB)` · `>20 GB`: in-RAM (`100%` existing speed) · Blackwell `64K` VRAM KV + `[DB-TILES]` |
| **`24 GB`** | RTX 4090 / RTX 3090 (`24 GB` stock) | `Full-VRAM 24GB` | **`512K` (`524,288`)** | Engine default (`100%` existing speed) · Hot VRAM `128K` + Progressive Dynamic NTK (`>256K`) |
| **`32 GB`** | RTX 5090 (`32 GB`) | `Full-VRAM 32GB+` | **`1M` (`1,048,576`)** | Engine default (`100%` existing speed) · Pure VRAM `5,760 MiB` · Progressive Dynamic NTK (`>256K`) |

- **Physical GPU Benchmarks (`lowbit=0`)**:
  - **Linux `RTX 4070 Ti SUPER 16GB` (`sm_89`, `v0.4.3` verified run)**: **`190.55 tok/s` avg** / **`213.7 tok/s` steady** / **code `268.3 tok/s`** / **`117.0 ms` TTFT**.
  - **Windows RTX 5080 (`16 GB`, `v0.4.2` live `35K` agent harness)**: Turn 1 Cold **`30.2s` (`~1,156 tok/s`)**, Turn 2 Cached **`0.14s` (`100%` reuse)**, Cindy live chat **`0.15s` TTFT / `306.5 tok/s`**, concurrent title **`461.5 tok/s`**, **zero `503` timeouts**; `v0.4.1` baseline **`348.9 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`344.3 tok/s`** (`λ=0.0`, `960943dc5842bd73`, `53.2 ms`, `96.0%` hit).
  - **Windows RTX 5090 (`32 GB`, `400 W` min limit, peak `410.8 W`)**: **`1,105.4 tok/s`** (`C=8 1,679.8`, `C=16 2,413.4`).
  - **Windows RTX 4090 (`24 GB` stock, `300 W` min limit, avg `272.1 W`, peak `300.9 W`)**: 8-cat **`626.3 tok/s`**, `512K p28` **`501.8 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`500.4 tok/s`** (`λ=0.0`, `960943dc5842bd73`); 50-turn Korean hard topic-switching (`9,264` tok): Turn 2–50 median TTFT **`432.4 ms`**, mean **`628.4 tok/s`**, **`49/50`** accuracy (RTX 5080 `13,324` tok: **`397.2 tok/s`**, **`30/30`** zero-bleed/zero-loop; `max_tokens >= 512` recommended for verbose tables).
  - **Simulated VRAM caps (`lowbit=0`, stock `960943dc5842bd73`)**: `sm_89` `12 GB` **`254.6 tok/s`** (`sm_120a` `12 GB` **`270.2 tok/s`**) · `sm_89` `8 GB` **`137.0 tok/s`** (`sm_120a` `8 GB` **`161.3–162.7 tok/s`**, `16 GB` Low-RAM NVMe **`91.9 tok/s`**).

---

## 한국어 올인원 가이드 (`v0.4.5` — VRAM 8 GB + RAM 32 GB OOM 방지 & 실험적 Hybrid 오프로드)

- **`v0.4.5` 핵심 개선**: `VRAM 8 GB + RAM 32 GB` (및 `8/12 GB` VRAM + `≤36 GiB` RAM) 환경에서 호스트 핀드 RAM 및 Windows 커밋 차지 한도로 인한 OOM을 원천 차단하도록 **`8,192 MiB` 자동 Cold-Pin 상한 + 물리/커밋 `12 GiB` 안전 마진 + 기동 시 확정 호스트 OOM 자동 축소 재시도 (`8192 → 6144 → 4096 → 2048 MiB`)** 를 추가했습니다. 또한 이미 컴파일된 바이너리의 LFU 승격 + GPU 스테이징 경로를 시험할 수 있는 **`-OffloadProfile hybrid`** (`--offload-profile hybrid`, 기본값 `doorbell`) 및 `-ColdPinMiB`, `-CpuThreads`, `-PleNoBuffering` 옵션을 제공합니다.
- **Linux 실물 검증 (`RTX 4070 Ti SUPER 16GB`, `v0.4.3`)**: 평균 **`190.55 tok/s`** / steady **`213.7 tok/s`** / 코드 **`268.3 tok/s`** / TTFT **`117.0 ms`** 실물 동작이 검증되었습니다.
- **기존 Windows `v0.4.3` / `v0.4.4` 사용자**: **`SAKPUNG-Qwen4-v044-to-v045-Win-Patch.zip`** (`52,086 B`, `6`개 파일, SHA-256 `117af0b9d7d2a7d18b98eed4ab1ec1fec4db5f4ffc5bcd5882b0c65c7d23fd2f`)만 기존 폴더에 덮어쓰면 `models\`(`30.9 GiB`), `runtime\refusal-mode.json`, 워커 `.exe`를 전혀 건드리지 않고 **`v0.4.3`과 `v0.4.4` 모두에서** 즉시 `v0.4.5`로 업그레이드됩니다.
- **신규 Windows / Linux x86_64 사용자**: [v0.4.5 릴리즈](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.5)에서 Windows `SAKPUNG-Qwen4-AllRTX-AllInOne.zip` (`88,956,071 B`) 또는 Linux `SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz` (`92,179,510 B`)을 받아 3단계로 바로 실행할 수 있습니다.
