# SAKPUNG Qwen4-35B-A3B · All-RTX All-in-One (`v0.4.4` — Windows x64 & Linux x86_64)

**Unified NVIDIA RTX 30 / 40 / 50 (`8 GB – 32 GB VRAM`) · `v0.4.4` Automatic `PLE io=direct` Optimization for VRAM 8 GB + RAM 32 GB (and 8/12 GB + ≤44 GB RAM) Systems (`~10.7 GiB` RAM Freed) · `43 KB` Windows `v0.4.3 → v0.4.4` Patch ZIP · Default Uncensored (`λ=1.0`) + Optional Stock (`--censored` / `-Censored`, `λ=0.0`) · 100% Lossless `FMT_NVFP4` (`lowbit=0`)**

- **Windows x64 All-in-One ZIP (`v0.4.4`)**: [`SAKPUNG-Qwen4-AllRTX-AllInOne.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.4/SAKPUNG-Qwen4-AllRTX-AllInOne.zip) (`88,947,458 B`, `50` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.4/SAKPUNG-Qwen4-AllRTX-AllInOne.zip.sha256)
  - SHA-256: `dca5f6aecc30e468044b1dd68594b54d8d3c74278dd8ae575701d515d78677ac`
- **Windows x64 Lightweight Patch ZIP (`v0.4.2`/`v0.4.3 → v0.4.4`, `~43 KB`)**: [`SAKPUNG-Qwen4-v043-to-v044-Win-Patch.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.4/SAKPUNG-Qwen4-v043-to-v044-Win-Patch.zip) (`43,473 B`, `6` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.4/SAKPUNG-Qwen4-v043-to-v044-Win-Patch.zip.sha256)
  - SHA-256: `3a200be73a1ebb46861f03d2f0b345dc00925b61f5ded7d1ef2d81b572faadd4`
  - Overlays only the 6 updated scripts/docs + `SHA256SUMS.txt` while preserving `models\` (`30.9 GiB`), `runtime\refusal-mode.json`, and all native `.exe`/`.dll`/`.rvec`/`.bin` files 100% untouched.
- **Linux x86_64 Package (`v0.4.4`)**: [`SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.4/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz) (`92,173,784 B`, `44` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.4/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz.sha256)
  - SHA-256: `db909263716268695e8f8d6c0cbb6940b4a7e310a7527622b932ab6219741b18`
  - **Linux Verification Status**: x64 ELF 빌드(`sm_86` · `sm_89` · `sm_120a`, static `libstdc++`/`libgcc`)·C++ CPU 단위 테스트·오프라인 5티어 Dry-Run 검증 완료, **실물 RTX 30/40/50 리눅스 GPU 베타 피드백 환영**!
- **Bundled Refusal Vector (`runtime/qwen4_refusal_vec_v2.rvec`)**: `327,704 B` (`RVEC v1`, `40×2048`, layers `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`)
- **Release & Archives**: [Release `v0.4.4`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.4) · [`v0.4.3`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.3) · [`v0.4.2`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.2) · [`v0.4.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1) · [`v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0) · [`v0.4.0-preview.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1) · [`v0.3.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)

---

## What's New in `v0.4.4` — VRAM 8 GB + RAM 32 GB (and 8/12 GB + ≤44 GB RAM) Preset Optimization

- **Automatic `PLE io=direct` on `8 GB` / `12 GB` VRAM + `≤44 GB` RAM**: Streams `qwen4.ple4` directly from NVMe (`256 MiB` cache on `>20 GB` RAM, `128 MiB` cache on `≤20 GB` RAM) instead of pinning `10.73 GiB` in system RAM alongside `~14 GiB` of Tier 3 cold experts. This immediately frees **`~10.7 GiB` RAM** and eliminates `99%` RAM saturation / NVMe pagefile thrashing on `VRAM 8 GB + RAM 32 GB` (and `12 GB + ≤44 GB RAM`) PCs.
- **Zero Impact on Higher-Memory Systems**: `16 GB` (`>20 GB` RAM), `24 GB`, `32 GB` VRAM cards and `8 GB`/`12 GB` cards with `64+ GB` RAM keep `mode=auto` (100% existing in-RAM speed preserved).
- **Manual Control (`-PleIo` / `--ple-io`) & `/health` Visibility**: Override anytime with `-PleIo auto|ram|direct` (Windows) or `--ple-io auto|ram|direct` (Linux), and inspect live status via `/health` (`verification.ple_io_policy`, `ple_cache_mib`, `ple_io_reason`).
- **Bit-Identical Binaries & Model Weights**: All C++/CUDA workers (`.exe` & Linux ELF), `.rvec`, `cold_ahead_table.bin`, and all `30.9 GiB` Hugging Face weights remain **100% bit-identical**.

---

## Windows x64 Quick Upgrade (`v0.4.2` / `v0.4.3 → v0.4.4` Patch ZIP · `43 KB`)

Existing Windows `v0.4.2` or `v0.4.3` users can upgrade in seconds without re-downloading `88.9 MB` or touching `models\`:

```powershell
# Run inside your existing SAKPUNG-Qwen4 folder (models\ and runtime\refusal-mode.json stay untouched)
Expand-Archive -LiteralPath .\SAKPUNG-Qwen4-v043-to-v044-Win-Patch.zip -DestinationPath . -Force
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
- Manual PLE I/O override: `./start-sakpung-qwen4.sh --ple-io auto|ram|direct` (default `auto`).
- Offline preview for `VRAM 8 GB + RAM 32 GB`:
  `./start-sakpung-qwen4.sh --dry-run --sim-vram-gb 8 --sim-ram-gb 32 --sim-compute-cap 8.6`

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

## VRAM-Based 5-Tier Auto-Context (Freely Overrideable) & PLE I/O Policy (`lowbit=0`)

Every tier's context length is freely overrideable anytime via `--max-ctx <tokens>` / `-MaxCtx <tokens>` / `--max-context <tokens>`:

| VRAM Tier | Representative GPUs | Memory Mode | Default Auto-Context | Auto PLE I/O (`v0.4.4`) & KV / RoPE |
|---:|---|---|---|---|
| **`8 GB`** *(incl. `10 GB`)* | RTX 5060 / 4060 / 3070 / 3060 Ti (`8 GB`), RTX 3080 (`10 GB`) | `4-Tier 8GB` | **`96K` (`98,304`)** | **`≤44 GB RAM`: Auto `PLE io=direct` (`~10.7 GiB` RAM freed)** · `>44 GB`: engine default · Hot VRAM `8K` + Lazy Spill |
| **`12 GB`** | RTX 4070 Ti / RTX 5070 / 4070 / 3080 Ti / 3060 (`12 GB`) | `4-Tier 12GB` | **`128K` (`131,072`)** | **`≤44 GB RAM`: Auto `PLE io=direct` (`~10.7 GiB` RAM freed)** · `>44 GB`: engine default · Hot VRAM `16K` + Lazy Spill |
| **`16 GB`** | RTX 5080 / 5070 Ti / 4080 / 4070 Ti Super / 4060 Ti (`16 GB`) | `4-Tier 16GB` | **`256K` (`262,144`)** | `≤20 GB RAM`: `direct (128 MiB)` · `>20 GB`: in-RAM (`100%` existing speed) · Blackwell `64K` VRAM KV + `[DB-TILES]` |
| **`24 GB`** | RTX 4090 / RTX 3090 (`24 GB` stock) | `Full-VRAM 24GB` | **`512K` (`524,288`)** | Engine default (`100%` existing speed) · Hot VRAM `128K` + Progressive Dynamic NTK (`>256K`) |
| **`32 GB`** | RTX 5090 (`32 GB`) | `Full-VRAM 32GB+` | **`1M` (`1,048,576`)** | Engine default (`100%` existing speed) · Pure VRAM `5,760 MiB` · Progressive Dynamic NTK (`>256K`) |

- **Windows Physical GPU Benchmarks (`lowbit=0`)**:
  - **RTX 5080 (`16 GB`, `v0.4.2` live `35K` agent harness)**: Turn 1 Cold **`30.2s` (`~1,156 tok/s`)**, Turn 2 Cached **`0.14s` (`100%` reuse)**, Cindy live chat **`0.15s` TTFT / `306.5 tok/s`**, concurrent title **`461.5 tok/s`**, **zero `503` timeouts**; `v0.4.1` baseline **`348.9 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`344.3 tok/s`** (`λ=0.0`, `960943dc5842bd73`, `53.2 ms`, `96.0%` hit).
  - **RTX 5090 (`32 GB`, `400 W` min limit, peak `410.8 W`)**: **`1,105.4 tok/s`** (`C=8 1,679.8`, `C=16 2,413.4`).
  - **RTX 4090 (`24 GB` stock, `300 W` min limit, avg `272.1 W`, peak `300.9 W`)**: 8-cat **`626.3 tok/s`**, `512K p28` **`501.8 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`500.4 tok/s`** (`λ=0.0`, `960943dc5842bd73`); 50-turn Korean hard topic-switching (`9,264` tok): Turn 2–50 median TTFT **`432.4 ms`**, mean **`628.4 tok/s`**, **`49/50`** accuracy (RTX 5080 `13,324` tok: **`397.2 tok/s`**, **`30/30`** zero-bleed/zero-loop; `max_tokens >= 512` recommended for verbose tables).
  - **Simulated VRAM caps (`lowbit=0`, stock `960943dc5842bd73`)**: `sm_89` `12 GB` **`254.6 tok/s`** (`sm_120a` `12 GB` **`270.2 tok/s`**) · `sm_89` `8 GB` **`137.0 tok/s`** (`sm_120a` `8 GB` **`161.3–162.7 tok/s`**, `16 GB` Low-RAM NVMe **`91.9 tok/s`**).

---

## 한국어 올인원 가이드 (`v0.4.4` — VRAM 8 GB + RAM 32 GB 환경 최적화)

- **`v0.4.4` 핵심 최적화**: `VRAM 8 GB + RAM 32 GB` (및 `8 GB / 12 GB` VRAM + `≤44 GB` RAM) PC에서 `qwen4.ple4`(`10.73 GiB`)와 Cold 전문가가 RAM에 동시에 올라가며 `99%` RAM 포화·NVMe 페이지파일 스래싱이 발생하는 현상을 막기 위해, 해당 조건에서는 자동으로 **`PLE io=direct`** (`256 MiB` 캐시, `≤20 GB` RAM은 `128 MiB`)를 적용해 **`~10.7 GiB` RAM을 즉시 확보**합니다. `16 GB / 24 GB / 32 GB` VRAM 및 `64+ GB` RAM 환경의 기존 속도는 100% 그대로 유지되며 `-PleIo auto|ram|direct` / `--ple-io auto|ram|direct`로 언제든 수동 제어할 수 있습니다.
- **기존 Windows `v0.4.2` / `v0.4.3` 사용자**: **`SAKPUNG-Qwen4-v043-to-v044-Win-Patch.zip`** (`43,473 B`, `6`개 파일, SHA-256 `3a200be73a1ebb46861f03d2f0b345dc00925b61f5ded7d1ef2d81b572faadd4`)만 기존 폴더에 덮어쓰면 `models\`(`30.9 GiB`)와 `runtime\refusal-mode.json`, 워커 `.exe`를 전혀 건드리지 않고 즉시 `v0.4.4`로 업데이트됩니다.
- **신규 Windows / Linux x86_64 사용자**: [v0.4.4 릴리즈](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.4)에서 Windows `SAKPUNG-Qwen4-AllRTX-AllInOne.zip` (`88,947,458 B`) 또는 Linux `SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz` (`92,173,784 B`)을 받아 3단계로 바로 실행할 수 있습니다.
