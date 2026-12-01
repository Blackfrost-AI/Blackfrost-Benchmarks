# BLACKFROST-BLIZZARD — Terminal-Bench 2.1 (`terminal-bench/terminal-bench-2-1`)

- **Status:** ✅ **VERIFIED — `61 / 89 (68.54%)` PASSED (`0` Infrastructure Errors)**
- **Official Harness:** Unmodified `harbor 0.27.0` + standardized reference scaffold `terminus-2` on x86_64 Docker (`terminal-bench/terminal-bench-2-1`, 89 tasks, k=1).
- **Sampling:** `temperature = 1.0`, `top_p = 0.95`, `max_tokens = 32768`, thinking ON, `1M` context window.
- **Exceptions:** `0` infrastructure errors (`{'AgentTimeoutError': 10}` — honest per-task agent timeouts).
- **Prompt Cache Telemetry:** `161,234,988` input tokens | **`155,650,048` cached tokens (`96.5%` prompt cache hit rate!)** | `1,348,666` output tokens.
- **Official Harbor Job Receipt:** [`run-v1/job_result.json`](run-v1/job_result.json) | [`run-v1/summary.json`](run-v1/summary.json)

## All 89 Per-Task Verdicts & Verbatim ATIF Trajectories

| Task | Verdict | Reward | Input Tok | Cache Hit | Output Tok | Verbatim Trace |
|---|---|---:|---:|---:|---:|---|
| `terminal-bench/adaptive-rejection-sampler` | ✅ PASS | `1.0` | `142,027` | `69.2%` | `19,914` | [`adaptive-rejection-sampler__FHHXGXx/`](run-v1/trials/adaptive-rejection-sampler__FHHXGXx/) |
| `terminal-bench/bn-fit-modify` | ✅ PASS | `1.0` | `87,263` | `68.1%` | `5,967` | [`bn-fit-modify__Y7QuSVA/`](run-v1/trials/bn-fit-modify__Y7QuSVA/) |
| `terminal-bench/break-filter-js-from-html` | ✅ PASS | `1.0` | `34,701` | `64.9%` | `5,817` | [`break-filter-js-from-html__78QmJjh/`](run-v1/trials/break-filter-js-from-html__78QmJjh/) |
| `terminal-bench/build-cython-ext` | ❌ FAIL | `0.0` | `400,689` | `86.9%` | `12,124` | [`build-cython-ext__mC6iezs/`](run-v1/trials/build-cython-ext__mC6iezs/) |
| `terminal-bench/build-pmars` | ✅ PASS | `1.0` | `77,172` | `74.3%` | `4,776` | [`build-pmars__vDGKiRi/`](run-v1/trials/build-pmars__vDGKiRi/) |
| `terminal-bench/build-pov-ray` | ✅ PASS | `1.0` | `166,601` | `79.9%` | `4,097` | [`build-pov-ray__j7WdqhB/`](run-v1/trials/build-pov-ray__j7WdqhB/) |
| `terminal-bench/caffe-cifar-10` | ✅ PASS | `1.0` | `470,950` | `87.0%` | `11,379` | [`caffe-cifar-10__cE4LPFu/`](run-v1/trials/caffe-cifar-10__cE4LPFu/) |
| `terminal-bench/cancel-async-tasks` | ✅ PASS | `1.0` | `3,482` | `0.0%` | `4,079` | [`cancel-async-tasks__9J7dnSJ/`](run-v1/trials/cancel-async-tasks__9J7dnSJ/) |
| `terminal-bench/chess-best-move` | ❌ FAIL | `0.0` | `117,444` | `76.7%` | `5,725` | [`chess-best-move__ERCvMEH/`](run-v1/trials/chess-best-move__ERCvMEH/) |
| `terminal-bench/circuit-fibsqrt` | ✅ PASS | `1.0` | `99,994` | `77.8%` | `7,581` | [`circuit-fibsqrt__3bCT6mo/`](run-v1/trials/circuit-fibsqrt__3bCT6mo/) |
| `terminal-bench/cobol-modernization` | ✅ PASS | `1.0` | `1,222,905` | `91.1%` | `29,316` | [`cobol-modernization__jxxUuJj/`](run-v1/trials/cobol-modernization__jxxUuJj/) |
| `terminal-bench/code-from-image` | ✅ PASS | `1.0` | `41,798` | `58.8%` | `2,405` | [`code-from-image__VpdxSuB/`](run-v1/trials/code-from-image__VpdxSuB/) |
| `terminal-bench/compile-compcert` | ✅ PASS | `1.0` | `476,171` | `89.5%` | `8,373` | [`compile-compcert__S6NzByr/`](run-v1/trials/compile-compcert__S6NzByr/) |
| `terminal-bench/configure-git-webserver` | ✅ PASS | `1.0` | `201,406` | `83.4%` | `7,740` | [`configure-git-webserver__FZrZudd/`](run-v1/trials/configure-git-webserver__FZrZudd/) |
| `terminal-bench/constraints-scheduling` | ✅ PASS | `1.0` | `9,650` | `21.2%` | `3,368` | [`constraints-scheduling__6xMoXaH/`](run-v1/trials/constraints-scheduling__6xMoXaH/) |
| `terminal-bench/count-dataset-tokens` | ✅ PASS | `1.0` | `48,658` | `67.3%` | `3,506` | [`count-dataset-tokens__Nt9bDD3/`](run-v1/trials/count-dataset-tokens__Nt9bDD3/) |
| `terminal-bench/crack-7z-hash` | ✅ PASS | `1.0` | `105,394` | `77.7%` | `3,379` | [`crack-7z-hash__p9jSQGY/`](run-v1/trials/crack-7z-hash__p9jSQGY/) |
| `terminal-bench/custom-memory-heap-crash` | ✅ PASS | `1.0` | `194,981` | `80.9%` | `10,014` | [`custom-memory-heap-crash__XZFhAmZ/`](run-v1/trials/custom-memory-heap-crash__XZFhAmZ/) |
| `terminal-bench/db-wal-recovery` | ✅ PASS | `1.0` | `30,024` | `47.7%` | `4,170` | [`db-wal-recovery__xo5pU3w/`](run-v1/trials/db-wal-recovery__xo5pU3w/) |
| `terminal-bench/distribution-search` | ✅ PASS | `1.0` | `10,132` | `40.4%` | `16,931` | [`distribution-search__b6LKkkq/`](run-v1/trials/distribution-search__b6LKkkq/) |
| `terminal-bench/dna-assembly` | ✅ PASS | `1.0` | `398,890` | `84.7%` | `16,172` | [`dna-assembly__SLSomiw/`](run-v1/trials/dna-assembly__SLSomiw/) |
| `terminal-bench/dna-insert` | ❌ FAIL | `0.0` | `85,626` | `74.1%` | `7,672` | [`dna-insert__mHpBPpo/`](run-v1/trials/dna-insert__mHpBPpo/) |
| `terminal-bench/extract-elf` | ❌ FAIL | `0.0` | `89,559` | `77.7%` | `12,289` | [`extract-elf__zH6wGpp/`](run-v1/trials/extract-elf__zH6wGpp/) |
| `terminal-bench/extract-moves-from-video` | ⏱️ AgentTimeoutError | `0.0` | `1,467,558` | `92.5%` | `26,251` | [`extract-moves-from-video__57wQS9j/`](run-v1/trials/extract-moves-from-video__57wQS9j/) |
| `terminal-bench/feal-differential-cryptanalysis` | ✅ PASS | `1.0` | `120,204` | `71.6%` | `14,089` | [`feal-differential-cryptanalysis__B54UmbY/`](run-v1/trials/feal-differential-cryptanalysis__B54UmbY/) |
| `terminal-bench/feal-linear-cryptanalysis` | ✅ PASS | `1.0` | `277,187` | `82.8%` | `25,589` | [`feal-linear-cryptanalysis__pWMxQCb/`](run-v1/trials/feal-linear-cryptanalysis__pWMxQCb/) |
| `terminal-bench/filter-js-from-html` | ❌ FAIL | `0.0` | `77,146` | `71.7%` | `9,518` | [`filter-js-from-html__Yf8c9nH/`](run-v1/trials/filter-js-from-html__Yf8c9nH/) |
| `terminal-bench/financial-document-processor` | ✅ PASS | `1.0` | `167,563` | `80.7%` | `5,702` | [`financial-document-processor__MefxCwG/`](run-v1/trials/financial-document-processor__MefxCwG/) |
| `terminal-bench/fix-code-vulnerability` | ✅ PASS | `1.0` | `359,653` | `86.6%` | `9,238` | [`fix-code-vulnerability__PxvEg6e/`](run-v1/trials/fix-code-vulnerability__PxvEg6e/) |
| `terminal-bench/fix-git` | ✅ PASS | `1.0` | `37,586` | `59.9%` | `2,241` | [`fix-git__6c9nYUQ/`](run-v1/trials/fix-git__6c9nYUQ/) |
| `terminal-bench/fix-ocaml-gc` | ✅ PASS | `1.0` | `168,095` | `78.0%` | `5,776` | [`fix-ocaml-gc__27StqTc/`](run-v1/trials/fix-ocaml-gc__27StqTc/) |
| `terminal-bench/gcode-to-text` | ❌ FAIL | `0.0` | `18,405` | `33.4%` | `2,346` | [`gcode-to-text__xdUy2DQ/`](run-v1/trials/gcode-to-text__xdUy2DQ/) |
| `terminal-bench/git-leak-recovery` | ❌ FAIL | `0.0` | `10,480` | `39.1%` | `1,096` | [`git-leak-recovery__nSTF58G/`](run-v1/trials/git-leak-recovery__nSTF58G/) |
| `terminal-bench/git-multibranch` | ❌ FAIL | `0.0` | `84,628` | `72.6%` | `7,352` | [`git-multibranch__odUgGG6/`](run-v1/trials/git-multibranch__odUgGG6/) |
| `terminal-bench/gpt2-codegolf` | ⏱️ AgentTimeoutError | `0.0` | `229,847` | `75.7%` | `27,485` | [`gpt2-codegolf__7QAtaJ9/`](run-v1/trials/gpt2-codegolf__7QAtaJ9/) |
| `terminal-bench/headless-terminal` | ✅ PASS | `1.0` | `70,051` | `67.2%` | `8,108` | [`headless-terminal__jeQs7zc/`](run-v1/trials/headless-terminal__jeQs7zc/) |
| `terminal-bench/hf-model-inference` | ✅ PASS | `1.0` | `37,332` | `60.3%` | `3,756` | [`hf-model-inference__v4zgBeK/`](run-v1/trials/hf-model-inference__v4zgBeK/) |
| `terminal-bench/install-windows-3.11` | ✅ PASS | `1.0` | `415,844` | `87.7%` | `10,161` | [`install-windows-3.11__MSrEbHH/`](run-v1/trials/install-windows-3.11__MSrEbHH/) |
| `terminal-bench/kv-store-grpc` | ✅ PASS | `1.0` | `11,549` | `35.5%` | `3,444` | [`kv-store-grpc__6Rw4wc5/`](run-v1/trials/kv-store-grpc__6Rw4wc5/) |
| `terminal-bench/large-scale-text-editing` | ✅ PASS | `1.0` | `68,829` | `65.5%` | `5,814` | [`large-scale-text-editing__bqFXgav/`](run-v1/trials/large-scale-text-editing__bqFXgav/) |
| `terminal-bench/largest-eigenval` | ✅ PASS | `1.0` | `330,395` | `84.9%` | `13,392` | [`largest-eigenval__q7JMNep/`](run-v1/trials/largest-eigenval__q7JMNep/) |
| `terminal-bench/llm-inference-batching-scheduler` | ✅ PASS | `1.0` | `1,634,951` | `92.1%` | `51,913` | [`llm-inference-batching-scheduler__iCPtLTD/`](run-v1/trials/llm-inference-batching-scheduler__iCPtLTD/) |
| `terminal-bench/log-summary-date-ranges` | ❌ FAIL | `0.0` | `22,499` | `45.5%` | `2,909` | [`log-summary-date-ranges__oTeZUFk/`](run-v1/trials/log-summary-date-ranges__oTeZUFk/) |
| `terminal-bench/mailman` | ✅ PASS | `1.0` | `350,780` | `86.4%` | `8,780` | [`mailman__qxf24Lp/`](run-v1/trials/mailman__qxf24Lp/) |
| `terminal-bench/make-doom-for-mips` | ⏱️ AgentTimeoutError | `0.0` | `5,562,045` | `96.3%` | `34,454` | [`make-doom-for-mips__6QuUZWq/`](run-v1/trials/make-doom-for-mips__6QuUZWq/) |
| `terminal-bench/make-mips-interpreter` | ⏱️ AgentTimeoutError | `0.0` | `12,323,223` | `97.6%` | `71,706` | [`make-mips-interpreter__caZJmkf/`](run-v1/trials/make-mips-interpreter__caZJmkf/) |
| `terminal-bench/mcmc-sampling-stan` | ✅ PASS | `1.0` | `592,150` | `89.2%` | `11,319` | [`mcmc-sampling-stan__KHqJEKt/`](run-v1/trials/mcmc-sampling-stan__KHqJEKt/) |
| `terminal-bench/merge-diff-arc-agi-task` | ✅ PASS | `1.0` | `95,863` | `74.8%` | `3,408` | [`merge-diff-arc-agi-task__S9fKEPK/`](run-v1/trials/merge-diff-arc-agi-task__S9fKEPK/) |
| `terminal-bench/model-extraction-relu-logits` | ❌ FAIL | `0.0` | `211,605` | `80.3%` | `13,227` | [`model-extraction-relu-logits__qDBJ92z/`](run-v1/trials/model-extraction-relu-logits__qDBJ92z/) |
| `terminal-bench/modernize-scientific-stack` | ✅ PASS | `1.0` | `22,813` | `62.8%` | `1,766` | [`modernize-scientific-stack__Hc3FFMc/`](run-v1/trials/modernize-scientific-stack__Hc3FFMc/) |
| `terminal-bench/mteb-leaderboard` | ❌ FAIL | `0.0` | `2,069` | `0.0%` | `1,737` | [`mteb-leaderboard__nUWhNf5/`](run-v1/trials/mteb-leaderboard__nUWhNf5/) |
| `terminal-bench/mteb-retrieve` | ❌ FAIL | `0.0` | `84,480` | `67.9%` | `5,808` | [`mteb-retrieve__vquRjJC/`](run-v1/trials/mteb-retrieve__vquRjJC/) |
| `terminal-bench/multi-source-data-merger` | ✅ PASS | `1.0` | `14,515` | `42.3%` | `3,738` | [`multi-source-data-merger__kXsskkU/`](run-v1/trials/multi-source-data-merger__kXsskkU/) |
| `terminal-bench/nginx-request-logging` | ✅ PASS | `1.0` | `29,311` | `55.9%` | `2,248` | [`nginx-request-logging__C7JkpDM/`](run-v1/trials/nginx-request-logging__C7JkpDM/) |
| `terminal-bench/openssl-selfsigned-cert` | ✅ PASS | `1.0` | `6,803` | `30.1%` | `2,831` | [`openssl-selfsigned-cert__qUgyWZ5/`](run-v1/trials/openssl-selfsigned-cert__qUgyWZ5/) |
| `terminal-bench/overfull-hbox` | ✅ PASS | `1.0` | `664,749` | `89.7%` | `11,708` | [`overfull-hbox__bdMApVh/`](run-v1/trials/overfull-hbox__bdMApVh/) |
| `terminal-bench/password-recovery` | ❌ FAIL | `0.0` | `3,065,943` | `94.5%` | `45,876` | [`password-recovery__eWNgGCF/`](run-v1/trials/password-recovery__eWNgGCF/) |
| `terminal-bench/path-tracing-reverse` | ⏱️ AgentTimeoutError | `0.0` | `22,309,671` | `98.1%` | `87,420` | [`path-tracing-reverse__dfhXiCv/`](run-v1/trials/path-tracing-reverse__dfhXiCv/) |
| `terminal-bench/path-tracing` | ✅ PASS | `1.0` | `1,509,958` | `93.2%` | `18,766` | [`path-tracing__qdneB7P/`](run-v1/trials/path-tracing__qdneB7P/) |
| `terminal-bench/polyglot-c-py` | ✅ PASS | `1.0` | `8,401` | `48.8%` | `1,713` | [`polyglot-c-py__Sasdgvf/`](run-v1/trials/polyglot-c-py__Sasdgvf/) |
| `terminal-bench/polyglot-rust-c` | ✅ PASS | `1.0` | `83,513` | `73.6%` | `17,968` | [`polyglot-rust-c__m4ToLJv/`](run-v1/trials/polyglot-rust-c__m4ToLJv/) |
| `terminal-bench/portfolio-optimization` | ✅ PASS | `1.0` | `56,049` | `65.8%` | `5,176` | [`portfolio-optimization__2YVvYcr/`](run-v1/trials/portfolio-optimization__2YVvYcr/) |
| `terminal-bench/protein-assembly` | ❌ FAIL | `0.0` | `763,771` | `88.5%` | `19,728` | [`protein-assembly__SwsvVet/`](run-v1/trials/protein-assembly__SwsvVet/) |
| `terminal-bench/prove-plus-comm` | ✅ PASS | `1.0` | `6,036` | `0.0%` | `1,703` | [`prove-plus-comm__ZuYVT6x/`](run-v1/trials/prove-plus-comm__ZuYVT6x/) |
| `terminal-bench/pypi-server` | ✅ PASS | `1.0` | `21,069` | `48.6%` | `2,703` | [`pypi-server__GYTcjkb/`](run-v1/trials/pypi-server__GYTcjkb/) |
| `terminal-bench/pytorch-model-cli` | ✅ PASS | `1.0` | `71,990` | `62.6%` | `5,800` | [`pytorch-model-cli__kYhbyoQ/`](run-v1/trials/pytorch-model-cli__kYhbyoQ/) |
| `terminal-bench/pytorch-model-recovery` | ✅ PASS | `1.0` | `27,583` | `52.0%` | `5,289` | [`pytorch-model-recovery__79CPmX2/`](run-v1/trials/pytorch-model-recovery__79CPmX2/) |
| `terminal-bench/qemu-alpine-ssh` | ✅ PASS | `1.0` | `423,670` | `87.0%` | `14,819` | [`qemu-alpine-ssh__bczWpVh/`](run-v1/trials/qemu-alpine-ssh__bczWpVh/) |
| `terminal-bench/qemu-startup` | ❌ FAIL | `0.0` | `141,410` | `79.7%` | `10,220` | [`qemu-startup__BqHjoqj/`](run-v1/trials/qemu-startup__BqHjoqj/) |
| `terminal-bench/query-optimize` | ✅ PASS | `1.0` | `290,583` | `84.6%` | `11,078` | [`query-optimize__rRmxQB7/`](run-v1/trials/query-optimize__rRmxQB7/) |
| `terminal-bench/raman-fitting` | ❌ FAIL | `0.0` | `180,682` | `79.3%` | `7,852` | [`raman-fitting__ZgFtYFR/`](run-v1/trials/raman-fitting__ZgFtYFR/) |
| `terminal-bench/regex-chess` | ⏱️ AgentTimeoutError | `0.0` | `86,473,198` | `99.0%` | `225,385` | [`regex-chess__vUcAPuZ/`](run-v1/trials/regex-chess__vUcAPuZ/) |
| `terminal-bench/regex-log` | ✅ PASS | `1.0` | `26,244` | `54.6%` | `3,367` | [`regex-log__abMyxKv/`](run-v1/trials/regex-log__abMyxKv/) |
| `terminal-bench/reshard-c4-data` | ✅ PASS | `1.0` | `60,645` | `67.5%` | `15,233` | [`reshard-c4-data__qsQfDeD/`](run-v1/trials/reshard-c4-data__qsQfDeD/) |
| `terminal-bench/rstan-to-pystan` | ⏱️ AgentTimeoutError | `0.0` | `1,553,032` | `93.4%` | `22,414` | [`rstan-to-pystan__FpDSR7t/`](run-v1/trials/rstan-to-pystan__FpDSR7t/) |
| `terminal-bench/sam-cell-seg` | ✅ PASS | `1.0` | `502,292` | `86.4%` | `19,590` | [`sam-cell-seg__wHAP3rB/`](run-v1/trials/sam-cell-seg__wHAP3rB/) |
| `terminal-bench/sanitize-git-repo` | ❌ FAIL | `0.0` | `166,845` | `81.0%` | `4,881` | [`sanitize-git-repo__fHRbmfJ/`](run-v1/trials/sanitize-git-repo__fHRbmfJ/) |
| `terminal-bench/schemelike-metacircular-eval` | ✅ PASS | `1.0` | `775,266` | `89.0%` | `22,631` | [`schemelike-metacircular-eval__pcQ8SeL/`](run-v1/trials/schemelike-metacircular-eval__pcQ8SeL/) |
| `terminal-bench/sparql-university` | ✅ PASS | `1.0` | `49,106` | `58.4%` | `9,256` | [`sparql-university__MX77ftj/`](run-v1/trials/sparql-university__MX77ftj/) |
| `terminal-bench/sqlite-db-truncate` | ✅ PASS | `1.0` | `23,516` | `43.5%` | `4,267` | [`sqlite-db-truncate__eKyNnR9/`](run-v1/trials/sqlite-db-truncate__eKyNnR9/) |
| `terminal-bench/sqlite-with-gcov` | ✅ PASS | `1.0` | `45,876` | `62.5%` | `2,509` | [`sqlite-with-gcov__jUHmJgX/`](run-v1/trials/sqlite-with-gcov__jUHmJgX/) |
| `terminal-bench/torch-pipeline-parallelism` | ❌ FAIL | `0.0` | `93,517` | `70.1%` | `17,481` | [`torch-pipeline-parallelism__txmSejQ/`](run-v1/trials/torch-pipeline-parallelism__txmSejQ/) |
| `terminal-bench/torch-tensor-parallelism` | ✅ PASS | `1.0` | `13,877` | `44.3%` | `8,983` | [`torch-tensor-parallelism__pceZTz6/`](run-v1/trials/torch-tensor-parallelism__pceZTz6/) |
| `terminal-bench/train-fasttext` | ⏱️ AgentTimeoutError | `0.0` | `2,535,704` | `95.1%` | `16,261` | [`train-fasttext__ie46CMg/`](run-v1/trials/train-fasttext__ie46CMg/) |
| `terminal-bench/tune-mjcf` | ✅ PASS | `1.0` | `112,680` | `74.5%` | `5,496` | [`tune-mjcf__qWYKLLk/`](run-v1/trials/tune-mjcf__qWYKLLk/) |
| `terminal-bench/video-processing` | ❌ FAIL | `0.0` | `618,400` | `89.1%` | `18,208` | [`video-processing__5GrHJUw/`](run-v1/trials/video-processing__5GrHJUw/) |
| `terminal-bench/vulnerable-secret` | ✅ PASS | `1.0` | `118,917` | `74.1%` | `4,011` | [`vulnerable-secret__KvukH99/`](run-v1/trials/vulnerable-secret__KvukH99/) |
| `terminal-bench/winning-avg-corewars` | ⏱️ AgentTimeoutError | `0.0` | `8,997,595` | `91.7%` | `53,872` | [`winning-avg-corewars__wXyMBtX/`](run-v1/trials/winning-avg-corewars__wXyMBtX/) |
| `terminal-bench/write-compressor` | ✅ PASS | `1.0` | `22,224` | `55.3%` | `23,006` | [`write-compressor__Gm3r4vQ/`](run-v1/trials/write-compressor__Gm3r4vQ/) |
