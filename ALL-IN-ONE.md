# SAKPUNG Qwen4-35B-A3B · All-RTX All-in-One (`v0.4.6` — Windows x64 & Linux x86_64)

**Unified NVIDIA RTX 30 / 40 / 50 (`8 GB – 32 GB VRAM`) · `v0.4.6` Complete Engine & Launcher Release for VRAM 8 GB + RAM 32 GB (and 8/12 GB + ≤44 GB RAM) Systems (Fresh C++/CUDA Native Workers Across All 3 Archs on Windows & Linux) · First Real Linux Physical GPU Result (`RTX 4070 Ti SUPER 16 GB`, `48 GB RAM`: `190.55 tok/s` overall / `213.7` steady / `code 268.3 tok/s` / `117.0 ms` TTFT) · Default Uncensored (`λ=1.0`) + Optional Stock (`--censored` / `-Censored`, `λ=0.0`) · 100% Lossless `FMT_NVFP4` (`lowbit=0`)**

- **Windows x64 Complete Package (`v0.4.6`)**: [`SAKPUNG-Qwen4-AllRTX-AllInOne.zip`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-AllInOne.zip) (`89,021,080 B`, `50` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-AllInOne.zip.sha256)
  - SHA-256: `4a124b77d209e5209b7ef48689da3f0ca3c0218ab0c4db70464990293b9ce904`
- **Linux x86_64 Complete Package (`v0.4.6`)**: [`SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz) (`92,256,038 B`, `44` files) · [`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz.sha256)
  - SHA-256: `e485fcd58d92400236d306f19a4cf9c9ce01e385575dacaf829c85fda6e0e6d0`
  - **First Real Linux Hardware Result (`v0.4.3`, `RTX 4070 Ti SUPER 16 GB`, `sm_89`, `48 GB RAM`, `Core Ultra 7 270K Plus`, `PLE direct`)**: **`190.55 tok/s` overall** / **`213.7 tok/s` steady (`runs 2–3`)** / **code `268.3 tok/s`** / **`117.0 ms` TTFT**, `RAM 6.78 / 45.26 GiB`, `VRAM 15,326 / 16,376 MiB`, `185.7 W`.
- **Upgrading from `v0.4.1`–`v0.4.4`**: Because `v0.4.6` ships freshly compiled native C++/CUDA workers (`sm_86`/`sm_89`/`sm_120a`) for both Windows and Linux, download the complete `v0.4.6` package and extract over your existing folder **while keeping `models\` (`30.9 GiB`) and `runtime\refusal-mode.json`** — no `31 GiB` model re-download is needed!
- **Bundled Refusal Vector (`runtime/qwen4_refusal_vec_v2.rvec`)**: `327,704 B` (`RVEC v1`, `40×2048`, layers `8..35`, `clamp=1`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`)
- **Release & Archives**: [Release `v0.4.6`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.6) · [`v0.4.4`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.4) · [`v0.4.3`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.3) · [`v0.4.2`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.2) · [`v0.4.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1) · [`v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0) · [`v0.4.0-preview.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1) · [`v0.3.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)

---

## What's New in `v0.4.6` — Complete Engine + Launcher Fix (`VRAM 8 GB + RAM 32 GB` & Linux)

1. **Native C++/CUDA Host RAM & Commit OOM Elimination (All 6 Workers Rebuilt for `sm_86` / `sm_89` / `sm_120a` on Windows & Linux)**:
   - Live physical RAM & Windows commit headroom guard (`SAKPUNG_MIN_HEADROOM_MIB=4096`), chunk-level `cudaHostAlloc` safe rollback (`cudaFreeHost` + pointer reset), conditional `cpu_cold_*` allocation (`if (cpu_cold_moe_enabled)`), and immediate `release_staging()` after model+drafter upload (`~256 MiB` freed right at startup).
   - Combined with launcher-level auto **`PLE io=direct`** (`~10.7 GiB` RAM freed on `8/12 GB` VRAM + `≤44 GB` RAM), **`8,192 MiB` auto Cold-Pin cap** + Windows commit `12 GiB` margin (`≤36 GiB` RAM), `SAKPUNG_MAX_PINNED_MIB` conflict cleanup, and confirmed startup host-OOM auto-shrink retry (`8192 → 6144 → 4096 → 2048 MiB`).
2. **Partial `db_cache` Dynamic Promotion on `T2` (`SAKPUNG_DB_PARTIAL` + `SAKPUNG_DB_BACK_T2_SLOTS=512`)**:
   - Prioritizes backing the tail `512` `T2_swap` expert slots before `T3a`, enabling online partial `db_cache` promotion on bounded-RAM `8 GB`/`12 GB` systems while keeping `T1` eviction-protected and `db_loan` strictly gated.
3. **ROAR-Style Layer-Wise `stream_prefill` + PLE Sector Coalescing (`SAKPUNG_STREAM_PREFILL`)**:
   - On `8 GB`/`12 GB` `direct` PLE long prompts (`≥768` tok), temporarily borrows `512` slots (`256×2` double buffer) from `T2` with `ready`/`consumed` CUDA event overlap, warms `T2` from the last-256 token routing histogram, restores `T2` via RAII guard, and coalesces multi-row PLE direct reads with 0-ULP bit parity.
   - *(Note: All `v0.4.6` C++ unit/property tests (`11/11 ctest`, `9/9` mutants killed) and launcher checks passed; physical `RTX 3060 Ti 8 GB + 32 GB RAM` re-benchmarking is pending post-release.)*
4. **Native Linux `/proc/meminfo` `MemAvailable` + cgroup v2 Memory Detection**:
   - Replaced fallback heuristics in the C++ worker with shared `/proc/meminfo` `MemTotal`/`MemAvailable` parsing and strict cgroup v2 upper-bound clamping.
5. **Experimental `-OffloadProfile hybrid` & Fine-Grained Controls**:
   - Default remains `doorbell` (safe path). Opt into `-OffloadProfile hybrid` (`--offload-profile hybrid`, LFU promotion + GPU staging; disables CUDA graph capture and adds per-layer D2H sync), `-ColdPinMiB`, `-CpuThreads`, `-PleNoBuffering`, `-StreamPrefill auto|on|off`, and `-DbPartial auto|on|off`. All are reported in `/health` `verification`.
6. **Zero Weight Changes**: All `30.9 GiB` Hugging Face model weights and `runtime/qwen4_refusal_vec_v2.rvec` remain **100% bit-identical**.

---

## 2-Minute A/B Test Matrix (`VRAM 8 GB + RAM 32 GB`)

| Axis | Windows PowerShell | Linux bash |
|---|---|---|
| **Offload Profile** | `.\Start-SAKPUNG-Qwen4.bat -OffloadProfile doorbell` vs `-OffloadProfile hybrid -CpuThreads 4` | `./start-sakpung-qwen4.sh --offload-profile doorbell` vs `--offload-profile hybrid --cpu-threads 4` |
| **Cold-Pin Cap** | `.\Start-SAKPUNG-Qwen4.bat -ColdPinMiB 8192` vs `-ColdPinMiB 5120` | `./start-sakpung-qwen4.sh --cold-pin-mib 8192` vs `--cold-pin-mib 5120` |
| **Stream Prefill / Partial DB** | `.\Start-SAKPUNG-Qwen4.bat -StreamPrefill on` vs `-StreamPrefill off` | `./start-sakpung-qwen4.sh --stream-prefill on` vs `--stream-prefill off` |
| **CPU Threads & PLE** | `.\Start-SAKPUNG-Qwen4.bat -OffloadProfile hybrid -CpuThreads 2` (`4`/`6`) · `-PleNoBuffering` | `./start-sakpung-qwen4.sh --ple-io direct` vs `--ple-io ram` |

---

## Windows x64 Upgrade (`v0.4.1`–`v0.4.4 → v0.4.6`) & Fresh Install

Existing `v0.4.1`–`v0.4.4` users simply extract the complete `v0.4.6` ZIP over their existing folder — **`models\` (`30.9 GiB`) and `runtime\refusal-mode.json` are NOT in the ZIP and remain 100% preserved**:

```powershell
# Upgrade in-place (models\ and runtime\refusal-mode.json stay untouched!)
Expand-Archive -LiteralPath .\SAKPUNG-Qwen4-AllRTX-AllInOne.zip -DestinationPath . -Force
.\Check-My-PC.bat
.\Start-SAKPUNG-Qwen4.bat
```

Fresh 3-step install:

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
tar -xzf SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz -C ~/sakpung-qwen4   # keeps ./models/ & ./runtime/refusal-mode.json on upgrade!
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

## VRAM-Based 5-Tier Auto-Context (Freely Overrideable) & `v0.4.6` Memory Architecture (`lowbit=0`)

Every tier's context length is freely overrideable anytime via `--max-ctx <tokens>` / `-MaxCtx <tokens>` / `--max-context <tokens>`:

| VRAM Tier | Representative GPUs | Memory Mode | Default Auto-Context | Auto Memory Guard (`v0.4.6`) & KV / RoPE |
|---:|---|---|---|---|
| **`8 GB`** *(incl. `10 GB`)* | RTX 5060 / 4060 / 3070 / 3060 Ti (`8 GB`), RTX 3080 (`10 GB`) | `4-Tier 8GB` | **`96K` (`98,304`)** | **`≤44 GB RAM`: Auto `PLE io=direct` (`~10.7 GiB` freed)** · **`≤36 GiB RAM`: Auto `8,192 MiB` Cold-Pin Cap + C++ 4 GiB Headroom/Rollback + Partial `db_cache` + Layer `stream_prefill`** |
| **`12 GB`** | RTX 4070 Ti / RTX 5070 / 4070 / 3080 Ti / 3060 (`12 GB`) | `4-Tier 12GB` | **`128K` (`131,072`)** | **`≤44 GB RAM`: Auto `PLE io=direct`** · **`≤36 GiB RAM`: Auto `8,192 MiB` Cold-Pin Cap + C++ 4 GiB Headroom/Rollback + Partial `db_cache` + Layer `stream_prefill`** |
| **`16 GB`** | RTX 5080 / 5070 Ti / 4080 / 4070 Ti SUPER / 4060 Ti (`16 GB`) | `4-Tier 16GB` | **`256K` (`262,144`)** | `≤20 GB RAM`: `direct (128 MiB)` · `>20 GB`: in-RAM (`100%` existing speed) · Blackwell `64K` VRAM KV + `[DB-TILES]` |
| **`24 GB`** | RTX 4090 / RTX 3090 (`24 GB` stock) | `Full-VRAM 24GB` | **`512K` (`524,288`)** | Engine default (`100%` existing speed) · Hot VRAM `128K` + Progressive Dynamic NTK (`>256K`) |
| **`32 GB`** | RTX 5090 (`32 GB`) | `Full-VRAM 32GB+` | **`1M` (`1,048,576`)** | Engine default (`100%` existing speed) · Pure VRAM `5,760 MiB` · Progressive Dynamic NTK (`>256K`) |

- **Physical GPU Benchmarks (`lowbit=0`)**:
  - **Linux `RTX 4070 Ti SUPER 16 GB` (`sm_89`, `48 GB RAM`, `Core Ultra 7 270K Plus`, `PLE direct`, `v0.4.3` verified run)**: **`190.55 tok/s` overall** / **`213.7 tok/s` steady (`runs 2–3`)** / **code `268.3 tok/s`** / **`117.0 ms` TTFT** (`RAM 6.78 / 45.26 GiB`, `VRAM 15,326 / 16,376 MiB`, `185.7 W`).
  - **Windows RTX 5080 (`16 GB`, `v0.4.2` live `35K` agent harness)**: Turn 1 Cold **`30.2s` (`~1,156 tok/s`)**, Turn 2 Cached **`0.14s` (`100%` reuse)**, Cindy live chat **`0.15s` TTFT / `306.5 tok/s`**, concurrent title **`461.5 tok/s`**, **zero `503` timeouts**; `v0.4.1` baseline **`348.9 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`344.3 tok/s`** (`λ=0.0`, `960943dc5842bd73`, `53.2 ms`, `96.0%` hit).
  - **Windows RTX 5090 (`32 GB`, `400 W` min limit, peak `410.8 W`)**: **`1,105.4 tok/s`** (`C=8 1,679.8`, `C=16 2,413.4`).
  - **Windows RTX 4090 (`24 GB` stock, `300 W` min limit, avg `272.1 W`, peak `300.9 W`)**: 8-cat **`626.3 tok/s`**, `512K p28` **`501.8 tok/s`** (`λ=1.0`, `87f5a8dc9bcf62e7`) / **`500.4 tok/s`** (`λ=0.0`, `960943dc5842bd73`); 50-turn Korean hard topic-switching (`9,264` tok): Turn 2–50 median TTFT **`432.4 ms`**, mean **`628.4 tok/s`**, **`49/50`** accuracy (RTX 5080 `13,324` tok: **`397.2 tok/s`**, **`30/30`** zero-bleed/zero-loop; `max_tokens >= 512` recommended for verbose tables).
  - **Simulated VRAM caps (`lowbit=0`, stock `960943dc5842bd73`)**: `sm_89` `12 GB` **`254.6 tok/s`** (`sm_120a` `12 GB` **`270.2 tok/s`**) · `sm_89` `8 GB` **`137.0 tok/s`** (`sm_120a` `8 GB` **`161.3–162.7 tok/s`**, `16 GB` Low-RAM NVMe **`91.9 tok/s`**). *(Physical `RTX 3060 Ti 8 GB + 32 GB RAM` re-bench on `v0.4.6` pending post-release.)*

---

## 한국어 올인원 가이드 (`v0.4.6` — `VRAM 8 GB + RAM 32 GB` C++/CUDA + 런처 통합 해결)

- **`v0.4.6` 핵심 완성 내용**:
  - **네이티브 C++/CUDA 6종 바이너리 전면 빌드 (Win/Linux × `sm_86`/`sm_89`/`sm_120a`)**: 실시간 물리 RAM/Windows 커밋 `4 GiB` 헤드룸(`SAKPUNG_MIN_HEADROOM_MIB=4096`) + `cudaHostAlloc` 청크 롤백 + `cpu_cold_*` 조건부 할당 + 업로드 직후 `release_staging()` (`~256 MiB` 즉시 회수), **`T2` 꼬리 `512` 슬롯 기반 부분 `db_cache` 동적 승격**, **`ROAR` 스타일 레이어 단위 `stream_prefill`**(`T2` `512` 슬롯 `256×2` 대여 + PLE 섹터 코얼레싱), **Linux `/proc/meminfo` `MemAvailable` + cgroup v2 탐지**를 엔진 본체에 모두 통합했습니다.
  - **런처 다층 보호**: 자동 `PLE io=direct` (`~10.7 GiB` RAM 절약) + `8,192 MiB` Cold-Pin 상한 + Windows 커밋 `12 GiB` 마진 + 기동 OOM 자동 축소 재시도(`8192 → 6144 → 4096 → 2048 MiB`) + 실험적 `-OffloadProfile hybrid` 지원. *(실물 `RTX 3060 Ti 8 GB + 32 GB RAM` 재측정은 배포 후 추가 진행 예정입니다.)*
- **첫 리눅스 실물 검증 (`v0.4.3`, `RTX 4070 Ti SUPER 16 GB`, `sm_89`, `48 GB RAM`, `Core Ultra 7 270K Plus`, `PLE direct`)**: 전체 **`190.55 tok/s`** / steady (`runs 2–3`) **`213.7 tok/s`** / 코드 **`268.3 tok/s`**, `TTFT 117.0 ms`, `RAM 6.78 / 45.26 GiB`, `VRAM 15,326 / 16,376 MiB`, `185.7 W`.
- **기존 `v0.4.1`~`v0.4.4` 사용자 업그레이드**: 새 C++/CUDA 바이너리가 포함되므로 [v0.4.6 릴리즈](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.6)에서 완전 패키지(`SAKPUNG-Qwen4-AllRTX-AllInOne.zip` 또는 `SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz`)를 받아 기존 폴더에 덮어쓰면 됩니다. **`models\` (`30.9 GiB`)와 `runtime\refusal-mode.json`은 그대로 보존**되므로 모델 재다운로드가 필요 없습니다!
