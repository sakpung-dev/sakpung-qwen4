# Third-Party Notices

SAKPUNG-Blackwell Core (`sakpung_blackwell_core`) is a 100% clean-room implementation.
This file records inspiration and the only permitted third-party header.
It is not a grant to copy upstream sources.

## Clean-room boundary

- The core is independent of other engines. It imports no external runtime code or compiled kernels.
- Published container behavior (YQK4 metadata, NVFP4 block layout, Q8_32 scales) is reimplemented from the SAKPUNG architecture contract. It is not a translation, mechanical rewrite, or adaptation of upstream source.
- Names that resemble upstream concepts describe the on-disk model contract, not copied implementation.

If a file cannot be explained from this contract and the C++20 / CUDA public specifications alone, it does not belong in this tree.

## Acknowledgments

The design draws on architectural ideas from the MIT-licensed work of Jesús Gulfo (v0.7.3, Copyright (c) 2026). No code or binaries from that project are distributed here.

### nlohmann/json

- Project: [nlohmann/json](https://github.com/nlohmann/json) 3.11.3
- License: MIT
- Copyright: SPDX-FileCopyrightText: 2013-2023 Niels Lohmann <https://nlohmann.me>
- Role: the only permitted third-party header, located at `../third_party/nlohmann/json.hpp`.
- Use: parse YQK4 metadata JSON. No other third-party JSON library is allowed.
- This header is consumed in place. It is not modified, and it is not treated as project-authored code.

MIT License (nlohmann/json)

Copyright (c) 2013-2023 Niels Lohmann

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Not third-party

Public headers under `include/sakpung/bw/`, the CMake skeleton, and every
translation unit owned by this core are original clean-room code. They must
compile as C++20 without CUDA headers and without external engine include paths.
