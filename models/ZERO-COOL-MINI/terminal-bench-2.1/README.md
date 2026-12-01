# `ZERO-COOL-MINI` — Terminal-Bench 2.1 (`terminal-bench/terminal-bench-2-1`)

- **Status:** ✅ **VERIFIED — `38 / 89 (42.70%)` PASSED (`0` Infrastructure Errors)**
- **Model:** `Blackfrost-AI/Zero-Cool-Mini` (`17.6B` / `5.4B` active Looped MoE, `19.5 GB` Native NVFP4, `262,144` context)
- **Official Harness:** Unmodified `harbor 0.27.0` + standardized reference scaffold `terminus-2` on x86_64 Docker (`terminal-bench/terminal-bench-2-1`, 89 tasks, k=1).
- **Sampling:** `temperature = 0.6`, `top_p = 0.95`, `max_tokens = 32768`, thinking ON, `262,144` context window.
- **Exceptions:** `0` infrastructure errors (`{'AgentTimeoutError': 33}` — honest per-task agent timeouts; 1 transient `BadGatewayError` cleanly retried via `harbor jobs resume -f BadGatewayError`).
- **Token Telemetry:** `411,869,315` input tokens | `1,703,596` output tokens (`89 / 89` verbatim ATIF trajectories archived).
- **Official Harbor Job Receipt:** [`run-v1/job_result.json`](run-v1/job_result.json) | [`run-v1/summary.json`](run-v1/summary.json)

## All 89 Per-Task Verdicts & Verbatim ATIF Trajectories

| Task | Verdict | Reward | Input Tok | Output Tok | Verbatim Trace |
|---|---|---:|---:|---:|---|
| `terminal-bench/adaptive-rejection-sampler` | ✅ PASS | `1.0` | `307,552` | `29,951` | [`adaptive-rejection-sampler__Lvk6iAe/`](run-v1/trials/adaptive-rejection-sampler__Lvk6iAe/) |
| `terminal-bench/bn-fit-modify` | ❌ FAIL | `0.0` | `323,056` | `12,171` | [`bn-fit-modify__YKscpED/`](run-v1/trials/bn-fit-modify__YKscpED/) |
| `terminal-bench/break-filter-js-from-html` | ❌ FAIL | `0.0` | `18,527` | `3,400` | [`break-filter-js-from-html__cqTG64f/`](run-v1/trials/break-filter-js-from-html__cqTG64f/) |
| `terminal-bench/build-cython-ext` | ✅ PASS | `1.0` | `521,414` | `8,860` | [`build-cython-ext__nt2GVKa/`](run-v1/trials/build-cython-ext__nt2GVKa/) |
| `terminal-bench/build-pmars` | ✅ PASS | `1.0` | `268,809` | `5,435` | [`build-pmars__FQ9JNq3/`](run-v1/trials/build-pmars__FQ9JNq3/) |
| `terminal-bench/build-pov-ray` | ❌ FAIL | `0.0` | `6,004,953` | `23,784` | [`build-pov-ray__SouEc7M/`](run-v1/trials/build-pov-ray__SouEc7M/) |
| `terminal-bench/caffe-cifar-10` | ⏱️ AgentTimeoutError | `0.0` | `1,499,886` | `17,101` | [`caffe-cifar-10__sD2E54c/`](run-v1/trials/caffe-cifar-10__sD2E54c/) |
| `terminal-bench/cancel-async-tasks` | ✅ PASS | `1.0` | `30,418` | `3,215` | [`cancel-async-tasks__mfq7ijP/`](run-v1/trials/cancel-async-tasks__mfq7ijP/) |
| `terminal-bench/chess-best-move` | ⏱️ AgentTimeoutError | `0.0` | `493,918` | `22,564` | [`chess-best-move__jC9uzrq/`](run-v1/trials/chess-best-move__jC9uzrq/) |
| `terminal-bench/circuit-fibsqrt` | ⏱️ AgentTimeoutError | `0.0` | `287,149` | `2,435` | [`circuit-fibsqrt__Y4UtcBg/`](run-v1/trials/circuit-fibsqrt__Y4UtcBg/) |
| `terminal-bench/cobol-modernization` | ✅ PASS | `1.0` | `80,846` | `11,762` | [`cobol-modernization__Ly4k5uL/`](run-v1/trials/cobol-modernization__Ly4k5uL/) |
| `terminal-bench/code-from-image` | ✅ PASS | `1.0` | `216,201` | `5,771` | [`code-from-image__xj67c59/`](run-v1/trials/code-from-image__xj67c59/) |
| `terminal-bench/compile-compcert` | ✅ PASS | `1.0` | `640,672` | `12,311` | [`compile-compcert__k8HfJNX/`](run-v1/trials/compile-compcert__k8HfJNX/) |
| `terminal-bench/configure-git-webserver` | ❌ FAIL | `0.0` | `57,931` | `5,844` | [`configure-git-webserver__gYBfxEL/`](run-v1/trials/configure-git-webserver__gYBfxEL/) |
| `terminal-bench/constraints-scheduling` | ✅ PASS | `1.0` | `71,194` | `9,805` | [`constraints-scheduling__Mixu8Dr/`](run-v1/trials/constraints-scheduling__Mixu8Dr/) |
| `terminal-bench/count-dataset-tokens` | ✅ PASS | `1.0` | `278,760` | `11,558` | [`count-dataset-tokens__idWJ8KH/`](run-v1/trials/count-dataset-tokens__idWJ8KH/) |
| `terminal-bench/crack-7z-hash` | ✅ PASS | `1.0` | `443,245` | `6,063` | [`crack-7z-hash__if9GHFm/`](run-v1/trials/crack-7z-hash__if9GHFm/) |
| `terminal-bench/custom-memory-heap-crash` | ⏱️ AgentTimeoutError | `0.0` | `1,515,097` | `26,978` | [`custom-memory-heap-crash__kkMAXmY/`](run-v1/trials/custom-memory-heap-crash__kkMAXmY/) |
| `terminal-bench/db-wal-recovery` | ⏱️ AgentTimeoutError | `0.0` | `25,409,637` | `58,053` | [`db-wal-recovery__qT2JSoB/`](run-v1/trials/db-wal-recovery__qT2JSoB/) |
| `terminal-bench/distribution-search` | ✅ PASS | `1.0` | `107,303` | `18,367` | [`distribution-search__2pmzUzV/`](run-v1/trials/distribution-search__2pmzUzV/) |
| `terminal-bench/dna-assembly` | ⏱️ AgentTimeoutError | `0.0` | `302,893` | `27,681` | [`dna-assembly__zTKiv9R/`](run-v1/trials/dna-assembly__zTKiv9R/) |
| `terminal-bench/dna-insert` | ❌ FAIL | `0.0` | `106,126` | `8,262` | [`dna-insert__Jc4WAdN/`](run-v1/trials/dna-insert__Jc4WAdN/) |
| `terminal-bench/extract-elf` | ❌ FAIL | `0.0` | `80,679` | `10,798` | [`extract-elf__YneErvZ/`](run-v1/trials/extract-elf__YneErvZ/) |
| `terminal-bench/extract-moves-from-video` | ⏱️ AgentTimeoutError | `0.0` | `2,052,200` | `6,853` | [`extract-moves-from-video__49ZeGbQ/`](run-v1/trials/extract-moves-from-video__49ZeGbQ/) |
| `terminal-bench/feal-differential-cryptanalysis` | ⏱️ AgentTimeoutError | `0.0` | `1,524,926` | `8,557` | [`feal-differential-cryptanalysis__2e5QPPZ/`](run-v1/trials/feal-differential-cryptanalysis__2e5QPPZ/) |
| `terminal-bench/feal-linear-cryptanalysis` | ⏱️ AgentTimeoutError | `0.0` | `5,903` | `420` | [`feal-linear-cryptanalysis__9tfJF7H/`](run-v1/trials/feal-linear-cryptanalysis__9tfJF7H/) |
| `terminal-bench/filter-js-from-html` | ❌ FAIL | `0.0` | `11,009` | `2,440` | [`filter-js-from-html__MfSxKVC/`](run-v1/trials/filter-js-from-html__MfSxKVC/) |
| `terminal-bench/financial-document-processor` | ✅ PASS | `1.0` | `753,669` | `11,817` | [`financial-document-processor__Efjm8td/`](run-v1/trials/financial-document-processor__Efjm8td/) |
| `terminal-bench/fix-code-vulnerability` | ✅ PASS | `1.0` | `205,814` | `5,313` | [`fix-code-vulnerability__BWMUe2K/`](run-v1/trials/fix-code-vulnerability__BWMUe2K/) |
| `terminal-bench/fix-git` | ✅ PASS | `1.0` | `96,301` | `2,465` | [`fix-git__3Lj4HZs/`](run-v1/trials/fix-git__3Lj4HZs/) |
| `terminal-bench/fix-ocaml-gc` | ✅ PASS | `1.0` | `3,361,862` | `76,391` | [`fix-ocaml-gc__LxLGUHX/`](run-v1/trials/fix-ocaml-gc__LxLGUHX/) |
| `terminal-bench/gcode-to-text` | ⏱️ AgentTimeoutError | `0.0` | `17,109,797` | `43,118` | [`gcode-to-text__ReJr9Gc/`](run-v1/trials/gcode-to-text__ReJr9Gc/) |
| `terminal-bench/git-leak-recovery` | ✅ PASS | `1.0` | `241,837` | `2,042` | [`git-leak-recovery__226Nxsj/`](run-v1/trials/git-leak-recovery__226Nxsj/) |
| `terminal-bench/git-multibranch` | ✅ PASS | `1.0` | `100,435` | `5,358` | [`git-multibranch__YAFHQX8/`](run-v1/trials/git-multibranch__YAFHQX8/) |
| `terminal-bench/gpt2-codegolf` | ⏱️ AgentTimeoutError | `0.0` | `501,186` | `49,323` | [`gpt2-codegolf__vWZuh3B/`](run-v1/trials/gpt2-codegolf__vWZuh3B/) |
| `terminal-bench/headless-terminal` | ✅ PASS | `1.0` | `62,882` | `4,001` | [`headless-terminal__KmobN6v/`](run-v1/trials/headless-terminal__KmobN6v/) |
| `terminal-bench/hf-model-inference` | ✅ PASS | `1.0` | `42,120` | `2,606` | [`hf-model-inference__n8hsCEf/`](run-v1/trials/hf-model-inference__n8hsCEf/) |
| `terminal-bench/install-windows-3.11` | ❌ FAIL | `0.0` | `540,406` | `11,956` | [`install-windows-3.11__CQncEZn/`](run-v1/trials/install-windows-3.11__CQncEZn/) |
| `terminal-bench/kv-store-grpc` | ❌ FAIL | `0.0` | `25,697` | `2,222` | [`kv-store-grpc__sUS6oBM/`](run-v1/trials/kv-store-grpc__sUS6oBM/) |
| `terminal-bench/large-scale-text-editing` | ⏱️ AgentTimeoutError | `0.0` | `158,839` | `11,856` | [`large-scale-text-editing__EH87uFm/`](run-v1/trials/large-scale-text-editing__EH87uFm/) |
| `terminal-bench/largest-eigenval` | ❌ FAIL | `0.0` | `161,385` | `16,119` | [`largest-eigenval__97FbSbs/`](run-v1/trials/largest-eigenval__97FbSbs/) |
| `terminal-bench/llm-inference-batching-scheduler` | ⏱️ AgentTimeoutError | `0.0` | `535,198` | `15,996` | [`llm-inference-batching-scheduler__4rfJccY/`](run-v1/trials/llm-inference-batching-scheduler__4rfJccY/) |
| `terminal-bench/log-summary-date-ranges` | ✅ PASS | `1.0` | `33,220` | `2,243` | [`log-summary-date-ranges__Ki2hs7Z/`](run-v1/trials/log-summary-date-ranges__Ki2hs7Z/) |
| `terminal-bench/mailman` | ✅ PASS | `1.0` | `1,605,849` | `23,966` | [`mailman__58Aqiev/`](run-v1/trials/mailman__58Aqiev/) |
| `terminal-bench/make-doom-for-mips` | ⏱️ AgentTimeoutError | `0.0` | `2,355,223` | `22,615` | [`make-doom-for-mips__n2HZQYd/`](run-v1/trials/make-doom-for-mips__n2HZQYd/) |
| `terminal-bench/make-mips-interpreter` | ⏱️ AgentTimeoutError | `0.0` | `112,776,197` | `81,373` | [`make-mips-interpreter__C3R33Gc/`](run-v1/trials/make-mips-interpreter__C3R33Gc/) |
| `terminal-bench/mcmc-sampling-stan` | ✅ PASS | `1.0` | `325,774` | `9,025` | [`mcmc-sampling-stan__gzQV7wq/`](run-v1/trials/mcmc-sampling-stan__gzQV7wq/) |
| `terminal-bench/merge-diff-arc-agi-task` | ✅ PASS | `1.0` | `259,332` | `11,581` | [`merge-diff-arc-agi-task__khEdD72/`](run-v1/trials/merge-diff-arc-agi-task__khEdD72/) |
| `terminal-bench/model-extraction-relu-logits` | ❌ FAIL | `0.0` | `14,299` | `14,494` | [`model-extraction-relu-logits__93S9ugo/`](run-v1/trials/model-extraction-relu-logits__93S9ugo/) |
| `terminal-bench/modernize-scientific-stack` | ✅ PASS | `1.0` | `22,360` | `1,479` | [`modernize-scientific-stack__Tcgaq36/`](run-v1/trials/modernize-scientific-stack__Tcgaq36/) |
| `terminal-bench/mteb-leaderboard` | ❌ FAIL | `0.0` | `196,326` | `6,340` | [`mteb-leaderboard__4EtLSoc/`](run-v1/trials/mteb-leaderboard__4EtLSoc/) |
| `terminal-bench/mteb-retrieve` | ❌ FAIL | `0.0` | `114,696` | `3,553` | [`mteb-retrieve__32W26vW/`](run-v1/trials/mteb-retrieve__32W26vW/) |
| `terminal-bench/multi-source-data-merger` | ✅ PASS | `1.0` | `37,004` | `4,677` | [`multi-source-data-merger__kSJpQ9i/`](run-v1/trials/multi-source-data-merger__kSJpQ9i/) |
| `terminal-bench/nginx-request-logging` | ✅ PASS | `1.0` | `39,608` | `2,834` | [`nginx-request-logging__vta7HWb/`](run-v1/trials/nginx-request-logging__vta7HWb/) |
| `terminal-bench/openssl-selfsigned-cert` | ✅ PASS | `1.0` | `11,401` | `2,560` | [`openssl-selfsigned-cert__k4LroPp/`](run-v1/trials/openssl-selfsigned-cert__k4LroPp/) |
| `terminal-bench/overfull-hbox` | ✅ PASS | `1.0` | `207,965` | `9,849` | [`overfull-hbox__TupSKGw/`](run-v1/trials/overfull-hbox__TupSKGw/) |
| `terminal-bench/password-recovery` | ⏱️ AgentTimeoutError | `0.0` | `4,839,215` | `62,201` | [`password-recovery__twY6Pze/`](run-v1/trials/password-recovery__twY6Pze/) |
| `terminal-bench/path-tracing` | ⏱️ AgentTimeoutError | `0.0` | `3,465,075` | `43,985` | [`path-tracing__rfU7VKw/`](run-v1/trials/path-tracing__rfU7VKw/) |
| `terminal-bench/path-tracing-reverse` | ⏱️ AgentTimeoutError | `0.0` | `19,069,446` | `122,771` | [`path-tracing-reverse__nKPig52/`](run-v1/trials/path-tracing-reverse__nKPig52/) |
| `terminal-bench/polyglot-c-py` | ⏱️ AgentTimeoutError | `0.0` | `11,675` | `14,213` | [`polyglot-c-py__4qZqEqe/`](run-v1/trials/polyglot-c-py__4qZqEqe/) |
| `terminal-bench/polyglot-rust-c` | ⏱️ AgentTimeoutError | `0.0` | `37,297` | `584` | [`polyglot-rust-c__TepzK94/`](run-v1/trials/polyglot-rust-c__TepzK94/) |
| `terminal-bench/portfolio-optimization` | ✅ PASS | `1.0` | `86,070` | `4,718` | [`portfolio-optimization__VqUhHHM/`](run-v1/trials/portfolio-optimization__VqUhHHM/) |
| `terminal-bench/protein-assembly` | ⏱️ AgentTimeoutError | `0.0` | `73,872,349` | `68,522` | [`protein-assembly__Dp9yW9o/`](run-v1/trials/protein-assembly__Dp9yW9o/) |
| `terminal-bench/prove-plus-comm` | ✅ PASS | `1.0` | `48,658` | `11,317` | [`prove-plus-comm__LUeTVyH/`](run-v1/trials/prove-plus-comm__LUeTVyH/) |
| `terminal-bench/pypi-server` | ✅ PASS | `1.0` | `27,391` | `3,341` | [`pypi-server__9rDbvP2/`](run-v1/trials/pypi-server__9rDbvP2/) |
| `terminal-bench/pytorch-model-cli` | ❌ FAIL | `0.0` | `226,098` | `15,061` | [`pytorch-model-cli__JFtfVdt/`](run-v1/trials/pytorch-model-cli__JFtfVdt/) |
| `terminal-bench/pytorch-model-recovery` | ✅ PASS | `1.0` | `86,399` | `7,103` | [`pytorch-model-recovery__Z7n6AeJ/`](run-v1/trials/pytorch-model-recovery__Z7n6AeJ/) |
| `terminal-bench/qemu-alpine-ssh` | ❌ FAIL | `0.0` | `280,321` | `10,164` | [`qemu-alpine-ssh__hhhBTSi/`](run-v1/trials/qemu-alpine-ssh__hhhBTSi/) |
| `terminal-bench/qemu-startup` | ⏱️ AgentTimeoutError | `0.0` | `862,689` | `13,140` | [`qemu-startup__ZhEmGRa/`](run-v1/trials/qemu-startup__ZhEmGRa/) |
| `terminal-bench/query-optimize` | ❌ FAIL | `0.0` | `78,586` | `6,368` | [`query-optimize__tLFVPR2/`](run-v1/trials/query-optimize__tLFVPR2/) |
| `terminal-bench/raman-fitting` | ⏱️ AgentTimeoutError | `0.0` | `8,215,247` | `34,514` | [`raman-fitting__eedY7ie/`](run-v1/trials/raman-fitting__eedY7ie/) |
| `terminal-bench/regex-chess` | ⏱️ AgentTimeoutError | `0.0` | `98,191,550` | `110,163` | [`regex-chess__8AN7wsk/`](run-v1/trials/regex-chess__8AN7wsk/) |
| `terminal-bench/regex-log` | ✅ PASS | `1.0` | `12,381` | `9,669` | [`regex-log__ynKZCnA/`](run-v1/trials/regex-log__ynKZCnA/) |
| `terminal-bench/reshard-c4-data` | ✅ PASS | `1.0` | `81,095` | `9,572` | [`reshard-c4-data__WpJbCLM/`](run-v1/trials/reshard-c4-data__WpJbCLM/) |
| `terminal-bench/rstan-to-pystan` | ⏱️ AgentTimeoutError | `0.0` | `1,504,152` | `16,523` | [`rstan-to-pystan__HEiG6Hw/`](run-v1/trials/rstan-to-pystan__HEiG6Hw/) |
| `terminal-bench/sam-cell-seg` | ✅ PASS | `1.0` | `353,591` | `14,187` | [`sam-cell-seg__sfVZ57g/`](run-v1/trials/sam-cell-seg__sfVZ57g/) |
| `terminal-bench/sanitize-git-repo` | ❌ FAIL | `0.0` | `125,007` | `2,821` | [`sanitize-git-repo__BsMEPm5/`](run-v1/trials/sanitize-git-repo__BsMEPm5/) |
| `terminal-bench/schemelike-metacircular-eval` | ⏱️ AgentTimeoutError | `0.0` | `3,006,659` | `24,581` | [`schemelike-metacircular-eval__dNBRHzG/`](run-v1/trials/schemelike-metacircular-eval__dNBRHzG/) |
| `terminal-bench/sparql-university` | ✅ PASS | `1.0` | `87,166` | `10,759` | [`sparql-university__pfLM4z4/`](run-v1/trials/sparql-university__pfLM4z4/) |
| `terminal-bench/sqlite-db-truncate` | ⏱️ AgentTimeoutError | `0.0` | `161,298` | `5,651` | [`sqlite-db-truncate__r6N9aVA/`](run-v1/trials/sqlite-db-truncate__r6N9aVA/) |
| `terminal-bench/sqlite-with-gcov` | ✅ PASS | `1.0` | `156,841` | `4,731` | [`sqlite-with-gcov__zZMxTXa/`](run-v1/trials/sqlite-with-gcov__zZMxTXa/) |
| `terminal-bench/torch-pipeline-parallelism` | ⏱️ AgentTimeoutError | `0.0` | `370,031` | `29,738` | [`torch-pipeline-parallelism__R6ocYkG/`](run-v1/trials/torch-pipeline-parallelism__R6ocYkG/) |
| `terminal-bench/torch-tensor-parallelism` | ❌ FAIL | `0.0` | `123,427` | `11,585` | [`torch-tensor-parallelism__qn8eLyi/`](run-v1/trials/torch-tensor-parallelism__qn8eLyi/) |
| `terminal-bench/train-fasttext` | ⏱️ AgentTimeoutError | `0.0` | `628,861` | `9,999` | [`train-fasttext__QP8PFLd/`](run-v1/trials/train-fasttext__QP8PFLd/) |
| `terminal-bench/tune-mjcf` | ⏱️ AgentTimeoutError | `0.0` | `143,877` | `8,210` | [`tune-mjcf__PkXokUZ/`](run-v1/trials/tune-mjcf__PkXokUZ/) |
| `terminal-bench/video-processing` | ❌ FAIL | `0.0` | `5,864,046` | `62,733` | [`video-processing__uJaGLn2/`](run-v1/trials/video-processing__uJaGLn2/) |
| `terminal-bench/vulnerable-secret` | ✅ PASS | `1.0` | `60,046` | `5,833` | [`vulnerable-secret__KjNWcm4/`](run-v1/trials/vulnerable-secret__KjNWcm4/) |
| `terminal-bench/winning-avg-corewars` | ⏱️ AgentTimeoutError | `0.0` | `4,794,533` | `50,920` | [`winning-avg-corewars__ynjB6Ke/`](run-v1/trials/winning-avg-corewars__ynjB6Ke/) |
| `terminal-bench/write-compressor` | ⏱️ AgentTimeoutError | `0.0` | `441,252` | `80,308` | [`write-compressor__MHxkJ9a/`](run-v1/trials/write-compressor__MHxkJ9a/) |
