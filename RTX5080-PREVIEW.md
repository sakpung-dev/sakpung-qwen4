# SAKPUNG Qwen4 · RTX 5080 preview

**v0.4.0-preview.1** is an optional Windows x64 build for Qwen4-35B-A3B NVFP4, PLE4 and the A5 DFlash-2 drafter. It uses one slot with an 8,192-token context. [Stable v0.3.0](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0) stays available for regular use. The preview changes the runtime only. It uses the same model weights.

**한국어** · RTX 5080 전용 시험판입니다. 반복 복구는 기본으로 꺼져 있습니다. [한국어 사용 안내](#한국어-사용-안내)와 아래 PowerShell 명령을 참고하세요.

## Install

Use Windows x64, 64-bit CPython 3.11, the Microsoft Visual C++ v14 x64 Redistributable, an NVIDIA driver compatible with CUDA 12.8 and a desktop GeForce RTX 5080 16 GB at `nvidia-smi` index 0. The launcher checks for at least 14,400 MiB free, at most 1,680 MiB used and at most 25% GPU activity. Leave room for changes in desktop memory use. The test system had 128 GB of RAM. We recommend 64 GB or more and 40 GB of free SSD space. A smaller system may page to disk.

Download the **Windows ZIP** and its **.sha256** file from the [preview release](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.4.0-preview.1). Save them together in a new folder. Open PowerShell there. If the ZIP is already extracted and verified, start at the Python commands in the extracted folder.

```powershell
$zip = 'sakpung-qwen4-v0.4.0-preview.1-win64-rtx5080.zip'
$expected = ((Get-Content -LiteralPath "$zip.sha256" -Raw) -split '\s+')[0]
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) { throw 'ZIP checksum mismatch' }
Expand-Archive -LiteralPath $zip -DestinationPath .\q4-preview
Set-Location .\q4-preview
```

Install the dependencies from the extracted folder. Download just the six [model files](https://huggingface.co/sakpung/Qwen4-35B-A3B-NVFP4) into a PLE4-only directory. Keep `qwen4.ple8` in a separate directory. The model files total about 30.9 GiB.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
.\.venv\Scripts\hf.exe download sakpung/Qwen4-35B-A3B-NVFP4 qwen4-35b-a3b-nvfp4.sakp qwen4.ple4 drafter-a5.sakp tokenizer.json cjk-ban-mask.bin sakpung-qwen4-40x256.prof --local-dir .\models
.\.venv\Scripts\python.exe -I -X utf8 -Bu .\serve_5080.py --preflight --check-files
.\.venv\Scripts\python.exe -I -X utf8 -Bu .\serve_5080.py --smoke --recovery
```

`--check-files` includes the large model files in the SHA-256 checks. `--preflight` exits before loading the model. `--smoke` checks chat and schema-constrained streaming on a temporary loopback port and exits. With recovery on it also checks the detector against a synthetic sequence. Wait for the worker to exit before starting another instance. Use `--models` to select an existing model directory.

## Start and use

Run one server at a time. Stop it with Ctrl+C in its terminal.

```powershell
.\.venv\Scripts\python.exe -I -X utf8 -Bu .\serve_5080.py --recovery
```

Omit `--recovery` for the same build with the original HTTP path. If your PowerShell policy permits local scripts, the equivalent shortcut is `.\Start-5080.ps1 -Recovery`. Its optional `-ModelDir` and `-Python` flags select existing files. The server binds only to `127.0.0.1`. It has no authentication. Keep it local.

In another PowerShell terminal, request reasoning explicitly. The default chat request does not enable it.

```powershell
$body = @{
    model = 'sakpung-qwen4-35b-a3b'
    messages = @(@{role='user'; content='What is 12 times 37? Give just the integer.'})
    reasoning_effort = 'high'
    max_tokens = 2048
    stream = $false
} | ConvertTo-Json -Depth 6
$r = Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:18772/v1/chat/completions' -ContentType 'application/json' -Body $body
$r.choices[0].message.content
$r.choices[0].finish_reason
$r.usage
$r.sakpung_stats.recovery
```

The last field is present only when a retry ran. A normal answer is expected to leave it empty.

## What the option changes

With `reasoning_effort` set to `low`, `medium` or `high`, the server watches for exact repeats during the initial reasoning phase. The repeated unit must be 1–128 tokens long and repeat at least eight times across at least 256 tokens. Detection requires at least 256 tokens left and no custom stop strings. Visible answers and schema-constrained generation are excluded.

After stopping and draining the first attempt, the server may retry once with the final newline after the opening reasoning marker removed. Both attempts share the generation limit. Prompt usage counts both inputs. Streaming keeps one response ID and preserves any reasoning chunks already sent. A retry can cost another prompt evaluation, change the answer or fail to finish.

In development, one repeated code exercise recovered the right answer at high effort and gave a wrong answer at low effort. Across 36 additional requests on 18 other tasks the detector never fired, and nine requests still hit the limit without an answer. The option cannot detect paraphrased loops or distinguish every intentional repetition. These observations do not establish a general accuracy or speed gain.

## 한국어 사용 안내

이 시험판은 Windows x64의 데스크톱 RTX 5080 16 GB 전용입니다. 한 번에 요청 한 개를 처리하며, 문맥은 8,192토큰입니다. 일반 사용에는 [기존 안정판](https://github.com/sakpung-dev/sakpung-qwen4/releases/tag/v0.3.0)도 계속 이용할 수 있습니다. 학습한 가중치는 바뀌지 않았습니다.

새 폴더에서 위 명령으로 ZIP 해시를 확인하고 압축을 풉니다. 64비트 Python 3.11 가상환경을 만든 뒤 모델 파일 여섯 개를 받습니다. PLE8과 섞이지 않게 별도 폴더를 사용하세요. 기존 파일이 있으면 다운로드를 건너뛰고 실행할 때 `--models`로 폴더를 지정합니다. `--preflight --check-files`로 파일을 확인하고 `--smoke --recovery`로 채팅과 JSON 응답을 점검합니다.

위 Python 실행 명령에 `--recovery`를 붙이고 요청에 `reasoning_effort`를 지정합니다. 끄려면 Ctrl+C로 종료한 뒤 `--recovery`를 빼고 다시 실행합니다. 로컬 스크립트를 실행할 수 있는 환경에서는 `.\Start-5080.ps1 -Recovery`도 사용할 수 있습니다. 앱에서는 로컬 주소 `http://127.0.0.1:18772/v1`을 사용합니다.

복구는 본문을 쓰기 전 추론에서 같은 토큰 구간이 길게 반복될 때만 남은 생성 한도 안에서 한 번 더 시도합니다. 재시도 여부는 `sakpung_stats.recovery`로 확인합니다. 스트리밍으로 이미 보낸 추론은 그대로 남고 사용량에는 두 시도가 모두 포함됩니다. 개발 중 같은 문제에서 high는 정답을 찾았고 low는 오답을 냈습니다. 별도 18문제의 36건에서는 복구가 발동하지 않았고, 9건은 본문 없이 한도에 도달했습니다. 표현을 바꿔 가며 반복하거나 계산 자체가 긴 경우에는 효과가 제한됩니다.
