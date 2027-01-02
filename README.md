<div align="center">

# SAKPUNG (삭풍 朔風) — Qwen4-35B-A3B (`v0.4.6`)

**Single-GPU Windows x64 CUDA Runtime for Qwen4-35B-A3B (`NVFP4 + PLE8/PLE4 + DFlash-2 / MTP`)**
**All-RTX All-in-One (`RTX 30 / 40 / 50` · `8–32 GB VRAM`) · Complete `VRAM 8 GB + RAM 32 GB` Engine + Launcher Fix (C++ Headroom/Rollback · Partial `db_cache` · Layer `stream_prefill` · Linux `/proc/meminfo` + cgroup v2) · First Real Linux Run (`RTX 4070 Ti SUPER 16 GB`: `190.55` overall / `213.7` steady / `code 268.3 tok/s`) · Windows x64 + Linux x86_64 (`sm_86`/`sm_89`/`sm_120a`) · Default Uncensored (`λ=1.0`) + Optional Stock (`--censored`/`-Censored`) · 4-Tier Lossless (`lowbit=0`) · 5-Tier Auto-Context (`96K → 1M`, Overrideable)**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-38bdf8?style=flat-square)](LICENSE)
[![Release: v0.4.6](https://img.shields.io/badge/Release-v0.4.6-34d399?style=flat-square)](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.6)
[![Hugging Face](https://img.shields.io/badge/Weights-Hugging%20Face-fbbf24?style=flat-square)](https://huggingface.co/sakpung/Qwen4-35B-A3B-NVFP4)
[![Website](https://img.shields.io/badge/Web-sakpung.com-a78bfa?style=flat-square)](https://sakpung.com)

</div>

---

## `v0.4.6` Complete All-RTX Release — Native Engine + Launcher Fix for `VRAM 8 GB + RAM 32 GB` & Linux (Windows x64 + Linux x86_64 · Recommended · Latest Stable)

**[Release `v0.4.6`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.6)** · **[Windows x64 `SAKPUNG-Qwen4-AllRTX-AllInOne.zip` (`89,021,080 B`)](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-AllInOne.zip)** ([`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-AllInOne.zip.sha256)) · **[Linux x64 `SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz` (`92,256,038 B`)](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz)** ([`.sha256`](https://github.com/sakpung-dev/sakpung-qwen4/releases/download/v0.4.6/SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz.sha256)) · **[Full Setup & Benchmarks / 올인원 가이드](ALL-IN-ONE.md)** · Archives: [`v0.4.4`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.4) · [`v0.4.3`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.3) · [`v0.4.2`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.2) · [`v0.4.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.1) · [`v0.4.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0) · [`v0.4.0-preview.1`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1) · [`v0.3.0`](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)

`v0.4.6` ships **all engine and launcher improvements in one complete release** (skipping `v0.4.5`) with freshly built native C++/CUDA workers across **all 3 architectures (`sm_86` / `sm_89` / `sm_120a`) on both Windows x64 and Linux x86_64**. It completely addresses **VRAM 8 GB + RAM 32 GB (and 8/12 GB + ≤44 GB RAM) systems** with live C++ physical/commit `4 GiB` headroom + chunk rollback + `cpu_cold_*` conditional allocation + `release_staging()`, auto `PLE io=direct`, `8,192 MiB` cold-pin cap + auto-shrink retry, **partial `db_cache` dynamic promotion** on `T2`, **ROAR-style layer-wise `stream_prefill`** borrowing `512` slots from `T2`, native **Linux `/proc/meminfo` `MemAvailable` + cgroup v2 detection**, and experimental `-OffloadProfile hybrid`. All `30.9 GiB` Hugging Face model weights remain **100% unchanged** — existing `v0.4.1`–`v0.4.4` users simply extract `v0.4.6` over their folder **while keeping `models\` and `runtime\refusal-mode.json`**. *(Physical `RTX 3060 Ti 8 GB + 32 GB RAM` re-bench pending post-release.)*

- **SHA-256 (`SAKPUNG-Qwen4-AllRTX-AllInOne.zip`, Windows x64 Complete)**: `4a124b77d209e5209b7ef48689da3f0ca3c0218ab0c4db70464990293b9ce904`
- **SHA-256 (`SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz`, Linux x86_64 Complete)**: `e485fcd58d92400236d306f19a4cf9c9ce01e385575dacaf829c85fda6e0e6d0`
- **First Real Linux Hardware Result (`v0.4.3`, `RTX 4070 Ti SUPER 16 GB`, `sm_89`, `48 GB RAM`, `Core Ultra 7 270K Plus`, `PLE direct`)**: **`190.55 tok/s` overall** / **`213.7 tok/s` steady (`runs 2–3`)** / **code `268.3 tok/s`**, `TTFT 117.0 ms`, `RAM 6.78 / 45.26 GiB`, `VRAM 15,326 / 16,376 MiB`, `185.7 W`.
- **Windows x64 Upgrade (`v0.4.1`–`v0.4.4 → v0.4.6`, keeps `models\` `30.9 GiB` & `runtime\refusal-mode.json`)**:
  ```powershell
  Expand-Archive -LiteralPath .\SAKPUNG-Qwen4-AllRTX-AllInOne.zip -DestinationPath . -Force
  .\Check-My-PC.bat && .\Start-SAKPUNG-Qwen4.bat
  ```
- **Linux x86_64 3-Step Quickstart (`RTX 30 / 40 / 50`)**:
  ```bash
  mkdir -p ~/sakpung-qwen4 && tar -xzf SAKPUNG-Qwen4-AllRTX-Linux-x64.tar.gz -C ~/sakpung-qwen4 && cd ~/sakpung-qwen4
  sha256sum -c SHA256SUMS.txt && ./check-my-pc.sh
  python3 -m venv .venv && ./.venv/bin/pip install -r requirements.txt
  ./.venv/bin/hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir ./models
  ./start-sakpung-qwen4.sh
  ```
- **Key Features Included (`v0.4.6` Complete)**:
  - **C++/CUDA Host RAM & Commit OOM Elimination (`v0.4.6`)**: Live physical/commit `4 GiB` headroom (`SAKPUNG_MIN_HEADROOM_MIB=4096`), chunk-level `cudaHostAlloc` safe rollback, conditional `cpu_cold_*` allocation, and immediate `release_staging()` (`~256 MiB` freed after upload) — backed by launcher `8,192 MiB` Cold-Pin cap, `12 GiB` Windows commit margin, and startup OOM auto-shrink retry (`8192 → 6144 → 4096 → 2048 MiB`).
  - **Partial `db_cache` Dynamic Promotion & ROAR-Style Layer-Wise `stream_prefill` (`v0.4.6`)**: Tail `512`-slot `T2` priority backing enables partial `db_cache` promotion (`SAKPUNG_DB_PARTIAL`), while long prompts (`≥768` tok on 8/12 GB direct PLE) borrow `512` slots (`256×2`) from `T2` for event-overlapped layer-wise `stream_prefill` + 0-ULP PLE sector coalescing (`-StreamPrefill` / `--stream-prefill`, `-DbPartial` / `--db-partial`).
  - **Native Linux `/proc/meminfo` `MemAvailable` + cgroup v2 (`v0.4.6`)**: Accurate container and Linux host memory budgets directly inside the C++ worker (`ctest 11/11 PASS`, `9/9` mutants killed).
  - **Experimental `-OffloadProfile hybrid` + Auto `PLE io=direct`**: Opt-in LFU promotion + GPU staging (`-OffloadProfile hybrid -CpuThreads 4`, default `doorbell`), `-ColdPinMiB`, `-PleNoBuffering`, and automatic `PLE io=direct` (`~10.7 GiB` RAM freed on `8/12 GB` + `≤44 GB` RAM).
  - **16 GB Blackwell (`RTX 5080`, `sm_120a`) 64K Pure-VRAM KV + `[DB-TILES]` 1024-Row Prefill + `REQ2` Reuse**: Live `35K` Windows agent measurements: **Turn 1 Cold `30.2s` (`~1,156 tok/s`)**, **Turn 2 Cached `0.14s` (`100%` reuse)**, **Cindy live chat `0.15s` TTFT / `306.5 tok/s`**, **concurrent title `461.5 tok/s`**, **zero `503` timeouts**.
  - **Live Safe-Prose SSE Streaming + `turn_lock` + `2s` `: keep-alive` Heartbeat (`300s` idle)**, **Giant System-Prompt Policy Guard (`MAX_POLICY_SYSTEM_CHARS = 1600`)**, and **USB / HDD / Network Storage Warning Guard**.
- **Default Uncensored (`λ=1.0`) + Optional Censored/Stock (`λ=0.0`)**: Bundles `runtime/qwen4_refusal_vec_v2.rvec` (`327,704 B`, SHA-256 `9b603218b2d15a9827254349f82867d491608373288d74d9dc94bbed3f25d7f1`), first-launch prompt persisted in `runtime/refusal-mode.json`, changeable anytime via `--uncensored` / `--censored` / `--refusal-lam` (Linux) or `-Uncensored` / `-Censored` / `-RefusalLam` (Windows).
- **6 Required `PLE4` Model Files** (`~30.9 GiB`, unchanged on Hugging Face; Windows CLI):
  ```powershell
  hf download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir .\models
  ```
- **VRAM-Based 5-Tier Auto-Context (Freely Overrideable via `--max-ctx` / `-MaxCtx` / `--max-context`)**:
  - `8 GB` *(incl. `10 GB`)*: **`96K` (`98,304`)** · `12 GB`: **`128K` (`131,072`)** · `16 GB`: **`256K` (`262,144`)** · `24 GB`: **`512K` (`524,288`)** · `32 GB`: **`1M` (`1,048,576`)**

### Measured Hardware Speeds (`lowbit=0` · Windows & Linux Physical + Simulated Reference)

| Measurement Type | Hardware / Workload | Auto-Context | Measured Result (`lowbit=0`) | Notes / Power Limit / `p28` Hash |
|---|---|---:|---:|---|
| **Linux Physical Card** | **RTX 4070 Ti SUPER (`16 GB`, `sm_89`, `48 GB RAM`, `Core Ultra 7 270K Plus`, `v0.4.3`, `PLE direct`)** | **`256K`** | **`190.55 tok/s` overall** · **`213.7` steady (`runs 2–3`)** · **code `268.3 tok/s`** | **TTFT `117.0 ms`** · `RAM 6.78 / 45.26 GiB` · `VRAM 15,326 / 16,376 MiB` · **`185.7 W`** |
| **`v0.4.2` Live Agent** | **RTX 5080 (`16 GB`, `sm_120a`, `64K VRAM KV` + `[DB-TILES]`)** | **`256K`** | Turn 1 Cold **`30.2s`** (`~1,156 tok/s`) · Turn 2 Cached **`0.14s`** (`100%` reuse) | Cindy **`0.15s` / `306.5 tok/s`** · Concurrent title **`461.5 tok/s`** · **zero `503` timeouts** |
| **Physical Card** | **RTX 5090 (`32 GB`, `sm_120a`)** | `1M` *(auto)* | **`1,105.4 tok/s`** *(embedded `1,106.0`)* · `C=8 1,679.8` · `C=16 2,413.4` | Min limit **`400 W`** *(rated `575 W`, `-30%` / `-175 W`)* · peak **`410.8 W`** (`99.7%` speed vs `575 W`) |
| **Physical Card** | **RTX 4090 (`24 GB` stock, `sm_89`, `Full-VRAM 24GB`)** | **`512K`** | **`501.8 tok/s`** *(λ=1.0)* · **`500.4 tok/s`** *(λ=0.0)* · `626.3` *(8-cat)* | Min limit **`300 W`** *(rated `450 W`, `-33%`)* · avg **`272.1 W`** (peak **`300.9 W`**) · `λ=1.0` `87f5a8dc9bcf62e7` / `λ=0.0` `960943dc5842bd73` |
| **Physical Card** | **RTX 5080 (`16 GB`, `sm_120a`, `4-Tier 16GB`, `v0.4.1`)** | **`256K`** | **`348.9 tok/s`** *(λ=1.0)* · **`344.3 tok/s`** *(λ=0.0; range `342.0–348.9`)* | Peak `15,322 / 16,303 MiB` · Prefill `53.2 ms` · Hit `96.0%` · `λ=1.0` `87f5a8dc9bcf62e7` / `λ=0.0` `960943dc5842bd73` |
| **Simulated VRAM Cap** | **`sm_120a` · `12 GB` / `8 GB` / `8 GB`+`16 GB` Low-RAM NVMe** | `128K` / `96K` / `96K` | **`270.2`** / **`161.3–162.7`** / **`91.9 tok/s`** | `<=20 GB` RAM uses Tier 4 `NVME_SSD_MMAP_COLD` · stock hash `960943dc5842bd73` |
| **Simulated VRAM Cap** | **`sm_89` · `16 GB` (`mix24`) / `12 GB` / `8 GB`** | `256K` / `128K` / `96K` | **`365.9`** / **`254.6`** / **`137.0 tok/s`** | 4-Tier Lossless Ada tiers · stock hash `960943dc5842bd73` *(physical `3060 Ti` re-bench pending)* |

- **`v0.4.1` 50-Turn Korean Hard Topic-Switching Dialogue (`50/50` turns, `λ=1.0`)**: **RTX 4090 (`300 W`, `9,264` tok)** Turn 2–50 median TTFT **`432.4 ms`**, mean **`628.4 tok/s`**, **`49/50`** accuracy · **RTX 5080 (`16 GB`, `13,324` tok)**: mean **`397.2 tok/s`**, **`30/30`** zero-bleed/zero-loop topic switches (`max_tokens >= 512` recommended for verbose tables).

> **한국어 요약 (`v0.4.6` 통합 완성본 — `VRAM 8 GB + RAM 32 GB` C++/CUDA + 런처 완전 해결 · Windows x64 + Linux x86_64)**: `v0.4.6`은 `v0.4.5`를 건너뛰고 **엔진 C++/CUDA 수정과 런처 안전망을 한 번에 통합 배포**하는 완성 릴리스입니다. Windows/Linux 양쪽 `sm_86`/`sm_89`/`sm_120a` 6종 바이너리를 모두 새로 빌드해 실시간 `4 GiB` 헤드룸·청크 롤백·`cpu_cold_*` 조건부 할당·`release_staging()`·**부분 `db_cache` 동적 승격**·**ROAR 스타일 레이어 단위 `stream_prefill`**·**Linux `/proc/meminfo` `MemAvailable` + cgroup v2 탐지**를 내장했으며, 자동 `PLE io=direct`, `8,192 MiB` Cold-Pin 상한+자동 축소 재시도, 실험적 `-OffloadProfile hybrid`까지 모두 포함합니다. 첫 리눅스 실물(`RTX 4070 Ti SUPER 16 GB`, `48 GB RAM`, `PLE direct`)에서 **`190.55 tok/s` 전체 / `213.7` steady / 코드 `268.3 tok/s` / `117.0 ms` TTFT / `185.7 W`** 가 검증되었습니다. 기존 `v0.4.1`~`v0.4.4` 사용자는 **`models\` (`30.9 GiB`)와 `runtime\refusal-mode.json`을 유지한 채** `v0.4.6` 전체 패키지를 덮어쓰면 됩니다. *(실물 `3060 Ti` 재측정은 배포 후 추가 진행 예정입니다.)*

---

> **[RTX 5080 preview · v0.4.0-preview.1](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1)** · [Setup and limitations / 설치 및 한계](RTX5080-PREVIEW.md)
>
> This optional Windows build uses PLE4, the A5 DFlash-2 drafter and one 8K slot. Add `--recovery` to allow a single retry for exact loops during reasoning. Recovery is off by default. The weights and stable v0.3.0 downloads are unchanged.
>
> **RTX 5080 시험판**은 추론 중 같은 토큰 구간이 길게 반복될 때 남은 생성 한도 안에서 한 번 더 시도합니다. 기본값은 꺼짐이며, 아래 벤치마크는 기존 배포판 기준입니다.

![SAKPUNG Qwen4-35B-A3B v0.4.6 Main Benchmark Card](media/SAKPUNG-Qwen4-RTX.png)

> **Release model (Core Open-Source + Staged Prebuilt Binaries):** The clean-room **`v0.1.0` core engine source** (`sakpung-qwen4-v0.1.0-source.zip`, Apache-2.0) is openly available. The **`v0.3.0` Windows x64 archives** (`sm120a` / `sm89` / `sm86`) bundle optimized binaries with tuned defaults embedded (no external config JSON required); full source publication will follow community feedback. Model weights and benchmark source files are not included — see `MODEL-SHA256SUMS.txt` and `THIRD_PARTY_NOTICES.md`.

## 한국어 설명

- **RTX 5090 (`32 GB`, `400 W`):** `C=1` 8종 평균 **`1,105.4 tok/s`** (내장 기본값 최종 바이너리 **`1,106.0 tok/s`**, `JSON 1,050.1`, 스키마 `3/3`, 첫 토큰 `96.4 ms`), `C=8` **`1,679.8 tok/s`**, `C=16` **`2,413.4 tok/s`**, `16`명 동시 JSON **`15.86×` (`16/16`, `601 ms` 겹침)**.
- **RTX 4090 (순정 `24 GB`, `300 W`):** 48 GB 개조 없이 `C=1` 8종 평균 **`626.3 tok/s`** (공개 내장 기본값 `sm89.zip` E2E 재스모크 **`625.8 tok/s`**, `JSON 3/3` / `pattern 3/3`, 평균 `275.3 W`), `8K` 프리필 **`791.4 ms` (`10,360.6 tok/s`)**, `12K` 프리필 **`1,338.6 ms` (`324.2 tok/s` 디코드)**, 2슬롯 동시 JSON `1,152 ms` 겹침 검증.
- **RTX 5080 (`16 GB`, `280 W`, `v0.3.0` 오프로딩 실측):** **`PCIe Gen5 x8`** 실사용 데스크톱 환경에서 **`Native MTP` (`clock + GPU-driven offload`)** 4종 평균 **`112.1 tok/s`** (**한국어 `122.4` · 피크 `129.8`**, 산문 `112.3`, 코드 `113.3`, 무스키마 JSON `100.3 tok/s`, 평균 **`140.9 W`** / 피크 `157.6 W`, `15,804 / 16,303 MiB`). *(초기 `52.6 tok/s`에서 환경변수 튜닝만으로 **`+112.9%` / `2.13×`** 향상; 이전 `v0.1.0` 오프로드 실측은 코드 `131.7` / `MTP 183.7` / 피크 `260.7 tok/s`.)*
- **RTX 3090 (`24 GB`, `sm_86`) & `8–12 GB` 지원 범위:** `3090`은 네이티브 빌드 통과 완료(실기 미측정, 제보 환영). **`v0.1.0` 오프로드 실측 기준** `12 GB` **`RTX 4070` 급** (**`126–134 tok/s`**) · `8 GB` **`RTX 3060 Ti / 4060`** (**`98 tok/s`**, `128K` 검증)을 지원합니다.
- **한국어 연속 50턴 (`5090 400 W`):** **`50/50` 완주**, 요청/응답 해시 **`50/50` 일치**, `2~50턴` 첫 토큰 중앙값 **`174.0 ms`**, 고정 채점 `16/19`(한계 3건 투명 공개).
- **원샷 설치 & 속도체크기:** 아래 `hf download`로 꼭 필요한 파일만 받고 `start_*.ps1` 실행 뒤 `python .\tools\bench_qwen4_http.py`로 본인 카드 속도를 바로 잴 수 있습니다.

---

## GPU Architecture Matrix (`50 / 40 / 30` Series Differentiation)

Each NVIDIA generation uses a dedicated compiled binary (`sm120a` / `sm89` / `sm86`) tailored to that hardware's instruction set and memory hierarchy:

| Generation & Archive | Target GPUs | Architecture-Specific Runtime Path | Power / Host Notes |
|---|---|---|---|
| **RTX 50 Series (`sm_120a`)**<br>`win64-sm120a.zip` | **RTX 5090 (`32 GB`)**, **5080 (`16 GB`)**, 5070 Ti (`16 GB`), 5070 (`12 GB`) | Native **FP4 Tensor Core** execution path, **TMA** async bulk copies, hardware **PDL** kernel launch overlap, dense MX fast-path | `5090` verified at **`400 W`** (`0%` offload, `256K` 4-bit KV in `1,440 MiB`) · `5080` verified at **`280 W`** (`Native MTP` offload, `PCIe Gen5 x8`) |
| **RTX 40 Series (`sm_89`)**<br>`win64-sm89.zip` | **RTX 4090 (`24 GB` stock)**, 4080 (`16 GB`), 4070 Ti Super (`16 GB`), 4070 Ti / 4070 (`12 GB`), 4060 (`8 GB`) | **Ada FP8 / register-level decode** + compatible 4-bit Tensor Core math path, host-mapped `PLE8` zero-copy lookup for unmodded `24 GB` | `RTX 4090` stock `24 GB` verified at **`300 W`** (`0%` expert offload, no `48 GB` mod) |
| **RTX 30 Series (`sm_86`)**<br>`win64-sm86.zip` | **RTX 3090 (`24 GB`)**, 3080 Ti / 3080 (`12 GB`), 3060 (`12 GB`), 3060 Ti (`8 GB`) | **Ampere-compatible software FP8→FP16**, `dp4a` & `cp.async` pipelines, L2 cache eviction hints, **hardware PDL disabled** (`SAKPUNG_ENABLE_HW_PDL=0`) | Native build verified (`0` errors); direct hardware benchmark pending |

---

## Full VRAM Tier Lineup (`8 GB → 32 GB`)

> **`v0.3.0` vs `v0.1.0` Transparency:** `32 GB` (`RTX 5090`), `24 GB` (`RTX 4090`), and `16 GB` (`RTX 5080`, `PCIe Gen5 x8`) are verified on **`v0.3.0`**. `8–12 GB` entries show prior **`v0.1.0` offload measurements** from the original Hugging Face model card (re-testing under `v0.3.0` is queued; community reports via `tools/bench_qwen4_http.py` are welcome).

| VRAM | Representative GPUs | Archive | Mode & Extra HF Files | Status | Measured Decode (`c=1`) |
|---:|---|---|---|---|---|
| **`32 GB`** | **RTX 5090** | `sm120a` | Full VRAM (`0%` offload) · `ple8` + `drafter-a5.sakp` | **`v0.3.0` Verified** (`400 W`) | **`1,105.4 tok/s`** (`1,106.0` embedded-defaults) · `C=16 2,413.4` |
| **`24 GB`** | **RTX 4090** (stock) | `sm89` | Full VRAM (`0%` offload) · `ple8` (or `ple4`) + `drafter-a5.sakp` | **`v0.3.0` Verified** (`300 W`) | **`626.3 tok/s`** (public `sm89.zip` E2E **`625.8`**) · `2`-slot JSON |
| **`24 GB`** | **RTX 3090** | `sm86` | Full VRAM (`0%` offload) · `ple8` (or `ple4`) + `drafter-a5.sakp` | **`v0.3.0` Build Verified** | Live benchmark pending |
| **`16 GB`** | **RTX 5080** · 5070 Ti · 4080 · 4070 Ti Super | `sm120a` / `sm89` | Expert offload · **`qwen4-mtp-native.sakp`** + `sakpung-qwen4-40x256.prof` | **`v0.3.0` Verified** (`280 W`, `Gen5 x8`) | **`112.1 tok/s`** 4-prompt mean (**KO `122.4`** · peak `129.8`) · prior `v0.1.0`: Code `131.7` / `MTP 183.7` / Peak `260.7` |
| **`12 GB`** | **RTX 5070** · 4070 · 3080 12G · 3060 12G | `sm120a` / `sm89` / `sm86` | Expert offload · `qwen4-mtp-native.sakp` + `sakpung-qwen4-40x256.prof` | `v0.1.0` Measured (`v0.3.0` pending) | **`126 – 134 tok/s`** (`RTX 4070` class) |
| **`8 GB`** | **RTX 4060** · 3060 Ti | `sm89` / `sm86` | Expert offload · `qwen4-mtp-native.sakp` + `sakpung-qwen4-40x256.prof` | `v0.1.0` Measured (`v0.3.0` pending) | **`98 tok/s`** short · `128K` ctx verified (large host RAM) |

---

## System Requirements

| Component | Requirement |
|---|---|
| OS | Windows 10/11 x64 |
| System RAM | **`32 GB` minimum** (use `qwen4.ple4`), **`64 GB+` recommended** (`qwen4.ple8` `20.48 GB` stays in host RAM) |
| Disk | `~45 GB` free for `PLE8` preset (`~36 GB` for `PLE4` preset) |
| Runtime | Python `3.10+`, NVIDIA driver for CUDA `12.8`, CUDA `12.8` runtime DLLs (including cuBLAS) on `PATH` |

---

## One-Shot Install & Quickstart (Windows x64)

### 1. Download the matching release archive

From [Releases (`v0.3.0`)](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0), download one archive for your GPU and extract it (each `v0.3.0` ZIP includes the binary with embedded defaults, HTTP server, Python bridges, `mix-train80.bin` `327,680 B` token-ID lexicon table with no plain-text payload, one-click PowerShell launcher, and internal `SHA256SUMS.txt`):

| Archive | Size | SHA-256 | Target |
|---|---:|---|---|
| `sakpung-qwen4-v0.1.0-source.zip` | `2,415,311 B` | `7f2a1242d59f86e587ef3daea7a4ac013fca0dde7275787b2785b4af8e63142f` | Apache-2.0 clean-room core source |
| `sakpung-qwen4-v0.3.0-win64-sm120a.zip` | `20,238,632 B` | `77d927b391ba6b664e16ebc712a73a281569f60570bbce55975c3f8f33ffad42` | **RTX 50 Series** (`sm_120a`) — verified |
| `sakpung-qwen4-v0.3.0-win64-sm89.zip` | `21,815,867 B` | `957357fe420a15e16efd48d56240c8d59d9d6811e9722f4d03b9d1d2430c5a9f` | **RTX 40 Series** (`sm_89`) — E2E verified (`625.8 tok/s`) |
| `sakpung-qwen4-v0.3.0-win64-sm86.zip` | `22,338,807 B` | `1584c49942554d97ac71d4b60ed96a9a932d39fcfbd44e7ad9765d0cf9ad84be` | **RTX 30 Series** (`sm_86`) — build verified, live pending |

### 2. Install Python dependencies & download ONLY the required files

Do **not** download the entire Hugging Face repo. Pick the preset matching your host RAM and VRAM:

```powershell
python -m pip install -r requirements.txt
python -m pip install -U huggingface_hub

# Preset A — RTX 5090 / 4090 / 3090 (64 GB+ host RAM, max speed & quality):
hf download sakpung/Qwen4-35B-A3B-NVFP4 `
  qwen4-35b-a3b-nvfp4.sakp qwen4.ple8 tokenizer.json cjk-ban-mask.bin drafter-a5.sakp `
  --local-dir .\models

# Preset B — 32 GB host RAM (swap qwen4.ple8 -> qwen4.ple4, 10.73 GiB):
hf download sakpung/Qwen4-35B-A3B-NVFP4 `
  qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 tokenizer.json cjk-ban-mask.bin drafter-a5.sakp `
  --local-dir .\models

# Optional add-on for 8–16 GB VRAM offload (MTP + expert priority profile):
hf download sakpung/Qwen4-35B-A3B-NVFP4 `
  qwen4-mtp-native.sakp sakpung-qwen4-40x256.prof `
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

# RTX 5080 / 16 GB offload — recommended Native MTP preset (PCIe Gen5 x8 tested: 112.1 tok/s 4-prompt mean, KO 122.4, peak 129.8)
$env:SAKPUNG_GPU_MODE = "auto"
$env:SAKPUNG_NVFP4_HYBRID_CPU = "0"
$env:SAKPUNG_EXPERT_POLICY = "clock"
$env:SAKPUNG_GPU_DRIVEN_OFFLOAD = "1"
$env:SAKPUNG_S14_COMMIT_ON_READ = "0"
$env:SAKPUNG_S14_DRAFT_CTX1K = "0"
$env:SAKPUNG_S15_HC_FUSE = "0"
$env:SAKPUNG_MTP_SHAPE = "tree5"
$env:SAKPUNG_MTP_TREE5_K3 = "1"
$env:SAKPUNG_EXPERT_STAGE_SLOTS = "128"
$env:SAKPUNG_MTP_ASYNC_COMMIT = "1"
$env:SAKPUNG_OFFLOAD_OVERLAP = "1"
python -Bu .\sakpung_q4_http_server.py --host 127.0.0.1 --port 8080 --worker .\sakpung_q4_worker.exe `
  --model-dir .\models --drafter-type mtp --drafter .\models\qwen4-mtp-native.sakp `
  --protocol req2 --max-slots 1 --slot-ctx 16384 --max-ctx 16384 --parallel-mode plain --spec-block 2
```

Optional launcher flags: `-Port 8080 -Gpu 0 -Python python`.

### 4. Verify & Benchmark Your GPU

```powershell
# Quick smoke check
curl.exe -s http://127.0.0.1:8080/v1/chat/completions `
  -H "Content-Type: application/json" `
  -d '{"model":"qwen4","messages":[{"role":"user","content":"Reply with OK."}],"max_tokens":16,"temperature":0}'

# Zero-dependency c=1 benchmark (TTFT, decode tok/s, JSON check, saves JSON report)
python .\tools\bench_qwen4_http.py --url http://127.0.0.1:8080 --max-tokens 128 --out bench_qwen4_result.json
```

Point any OpenAI-compatible client or web UI (Open WebUI, Cherry Studio, SillyTavern, Cursor, Cline, Python `openai` SDK) to base URL **`http://127.0.0.1:8080/v1`** (no API key required).

### Troubleshooting

- **`cublas64_12.dll` not found:** Install CUDA `12.8` runtime and ensure `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin` is on `PATH`.
- **Host RAM pressure on `32 GB` PCs:** Use `qwen4.ple4` (`10.73 GiB`) instead of `qwen4.ple8` (`19.07 GiB`).
- **Port `8080` already in use:** Pass `-Port 18080` to the launcher script.

---

## Visual Summary Sheets

| Sheet | File |
|---|---|
| Main summary (RTX 5090 / 4090 / 5080) | [`media/SAKPUNG-Qwen4-RTX.png`](media/SAKPUNG-Qwen4-RTX.png) |
| Quantization, power, VRAM & GPU matrix | [`media/SAKPUNG-Qwen4-RTX-Detail.png`](media/SAKPUNG-Qwen4-RTX-Detail.png) |
| Multi-slot throughput & concurrent JSON | [`media/SAKPUNG-Qwen4-Parallel-Guide.png`](media/SAKPUNG-Qwen4-Parallel-Guide.png) |
| Korean 50-turn & 4090 long-context prefill | [`media/SAKPUNG-Qwen4-Korean-50.png`](media/SAKPUNG-Qwen4-Korean-50.png) |

![SAKPUNG Qwen4-35B-A3B v0.4.6 Detail Sheet](media/SAKPUNG-Qwen4-RTX-Detail.png)
![Parallel & Concurrent JSON](media/SAKPUNG-Qwen4-Parallel-Guide.png)
![Korean 50-Turn & Long-Context](media/SAKPUNG-Qwen4-Korean-50.png)

---

## Benchmark Summary (`SpeedBench 419e598`)

Conditions: `C=1`, target input `1,024` / max output `128`, `temperature=0`, `seed=42`, one warm-up plus three measured runs per category (arithmetic mean, first measurement, no best-of-N selection).

| GPU | VRAM | Power Limit | `8`-Cat Mean | JSON (`schema`) | Pattern | Avg / Peak Power (`250 ms`) | Status |
|---|---|---:|---:|---:|---:|---:|---|
| **RTX 5090** (Blackwell) | `32 GB` | `400 W` | **`1,105.4 tok/s`** | **`1,050.1`** (`3/3`) | **`2,095.8`** (`3/3`) | `122.9 / 410.8 W` (`C=1`) | Measured |
| **RTX 4090** (Ada) | `24 GB` stock | `300 W` | **`626.3 tok/s`** *(ZIP E2E `625.8`)* | **`624.7`** (`3/3`) | **`1,457.3`** (`3/3`) | `272.1 / 300.9 W` (`C=1`) | Measured |
| **RTX 5080** (Blackwell) | `16 GB` | `280 W` | **`112.1 tok/s`** *(4-prompt, MTP)* | `100.3` *(schema-less)* | — | `140.9 / 157.6 W` (`C=1`) | `v0.3.0` offload (`Gen5 x8`) |
| **RTX 3090** (Ampere) | `24 GB` stock | — | Build verified | — | — | — | Community benchmarks welcome |

`RTX 5080` (`16 GB`, `280 W`, `PCIe Gen5 x8`, `Native MTP` + `clock` + `GPU-driven offload`, `bench_qwen4_http.py`, `warmup=1`, `runs=3`, `max_tokens=128`, `temperature=0`, desktop apps resident `848 MiB` idle, `15,804 / 16,303 MiB` peak VRAM):

| Category (`tok/s`) | Prose | Code | JSON (schema-less) | Korean | 4-Prompt Mean |
|---|---:|---:|---:|---:|---:|
| **RTX 5080 (`280 W`, `Gen5 x8`)** | **`112.3`** (`726.6 ms` TTFT) | **`113.3`** (`943.5 ms`) | **`100.3`** (`775.2 ms`) | **`122.4`** (`719.4 ms`, peak `129.8`) | **`112.1 tok/s`** |

*Note on `RTX 5080` tuning progression (`v0.3.0`, same machine, zero code rebuild): default `DFlash-2` (`52.6 tok/s`, missing lexicon path) → `DFlash-2` + `mix-train80.bin` (`84.4 tok/s`, inflated by schema-less `0`-digit loop on JSON; `65.0` excl. JSON) → `Native MTP` default (`71.9 tok/s`) → `HYBRID_CPU=0` (`81.9 tok/s`) → `tree5 + k3 + stage128 + async_commit + overlap` (`84.7 tok/s`) → **`clock + GPU_DRIVEN_OFFLOAD=1` + offload guards OFF** (**`112.1 tok/s`**, **`+112.9%`** vs initial).*

| Category (`tok/s`) | Prose | Code | JSON | Random | Literature | Pattern | Math | Reasoning |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **RTX 5090 (`400 W`)** | `1,013.0` | `953.8` | `1,050.1` | `694.2` | `816.3` | `2,095.8` | `1,103.1` | `1,117.2` |
| **RTX 4090 (`300 W`)** | `504.5` | `511.4` | `624.7` | `365.5` | `373.7` | `1,457.3` | `623.8` | `549.4` |

See [`benchmarks/summary-v030.json`](benchmarks/summary-v030.json) for machine-readable numbers.

---

## Quantization & Memory Layout

- **Model weights (`NVFP4`, `21.18 GB`):** All `10,240` routed experts resident in GPU VRAM on `24–32 GB` GPUs (`0%` expert offload); hot-expert offloading via `sakpung-qwen4-40x256.prof` on `8–16 GB` GPUs.
- **Per-layer embedding (`PLE8` `20.48 GB` / `PLE4` `10.73 GiB`):** Stored in host RAM so unmodded `24 GB` GPUs fit the model cleanly without VRAM mods.
- **KV cache (`4-bit`):** Compact footprint — `256K` KV uses **`1,440 MiB`** on RTX 5090 (`25,528 / 32,607 MiB` total); `16K` KV uses **`90 MiB`** on RTX 4090 (`22,472 / 24,564 MiB` total).

---

## Repository Layout

```text
.
├── README.md                    # Setup, 50/40/30 matrix, benchmarks, Korean summary
├── MODEL-SHA256SUMS.txt         # Checksums for Hugging Face weights & drafter-a5.sakp
├── requirements.txt             # Python runtime dependencies (tokenizers, jsonschema, referencing)
├── tools/bench_qwen4_http.py    # Zero-dependency c=1 HTTP SSE benchmark helper
├── benchmarks/summary-v030.json # Machine-readable benchmark summary
├── media/SAKPUNG-Qwen4-*.png    # 4 Retina benchmark summary cards
├── LICENSE                      # Apache-2.0
├── NOTICE
└── THIRD_PARTY_NOTICES.md
```

---

## Honest Limitations

- **RTX 3090 (`sm_86`):** Clean native build verified only; no in-house hardware benchmark yet. Community reports via `tools/bench_qwen4_http.py` are welcome.
- **`16 GB` VRAM offload (`RTX 5080`):** Measured on a real Windows desktop GPU (`PCIe Gen5 x8`, `848 MiB` desktop idle overhead) using `bench_qwen4_http.py` (`128` output tokens, `temp=0`, `n=3`). On `16 GB` offload, **`Native MTP`** (`--parallel-mode plain` with `clock + GPU-driven offload`) is recommended over `DFlash-2` (`88.7 tok/s` mean with `0`-digit repetition on schema-less JSON; `69.6 tok/s` excl. JSON). Prior `v0.1.0` benchmarks (`Code 131.7 / MTP 183.7 / Peak 260.7`) used longer `256–1024` token structured/coding prompts on the same machine; further `16 GB` headroom remains (VRAM reserve cap relaxation and async hybrid CPU transfer are planned for future releases).
- **`8–12 GB` VRAM offload (`RTX 4070 / 4060 / 3060 Ti`):** Listed figures come from prior **`v0.1.0`** measurements (`MTP` + offload). Dedicated `v0.3.0` low-VRAM re-verification is planned as follow-up work.
- **RTX 4090 (`sm_89`) public archive E2E:** Verified directly from the published `sakpung-qwen4-v0.3.0-win64-sm89.zip` (`625.8 tok/s`, `24/24`, JSON/schema/pattern `3/3`, `275.3 / 300.7 W` at `300 W` limit).
- **Korean 50-turn fixed checks:** `16/19` passed (`50/50` turns completed, `alerts=[]`). Three failed fixed assertions: early mention of the internal confirmation word in turn 1, a formatting difference on the turn-13 cost figure (value correct), and one omitted boolean in a schema-less JSON response in turn 20.
- **Structured output scope:** Schema-guided decoding applies when an explicit JSON schema is supplied via API; schema-less natural-language JSON prompts use unconstrained decoding.
- **Baseline quality note:** Core `v0.1.0` measured `WikiText-2 PPL 9.9686` (`NVFP4 + PLE8`); not re-measured in `v0.3.0`.

---

## License & Source Scope

Released under [`LICENSE`](LICENSE) (Apache-2.0). The `v0.1.0` clean-room core engine source is distributed in `sakpung-qwen4-v0.1.0-source.zip`; newer `v0.3.0` binaries are distributed as Windows x64 archives while we gather community feedback before deciding on full source publication. Third-party model weights, tokenizers, and benchmark datasets remain governed by their respective upstream licenses; see [`NOTICE`](NOTICE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
