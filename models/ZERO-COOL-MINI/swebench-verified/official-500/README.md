# `ZERO-COOL-MINI` — Official SWE-bench Verified (`500 / 500`)

- **Model:** `Blackfrost-AI/Zero-Cool-Mini` (`17.6B` / `5.4B` active Looped MoE, `19.5 GB` Native NVFP4, `262,144` context)
- **Dataset:** `SWE-bench/SWE-bench_Verified` (`test` split, **all 500 instances**)
- **Agent Harness:** `mini-swe-agent 2.4.6` (`step_limit=150`, `temperature=0.6`, `top_p=0.95`, `max_tokens=16384`, zero cost cap)
- **Official Grader:** `swebench 5.0.2` Docker evaluation harness (`--dataset_name SWE-bench/SWE-bench_Verified --max_workers 8`)

## Headline Verified Score

| Metric | Value |
|---|---:|
| **Resolved (All 500)** | **`360 / 500 (72.00%)`** |
| **Resolved (Non-Empty Patches)** | **`360 / 435 (82.76%)`** |
| **Wave 1 (`0:250`)** | `186 / 250 (74.40%)` |
| **Wave 2 (`250:500`)** | `174 / 250 (69.60%)` |
| **Submitted / Completed (Graded)** | `500` / `435` |
| **Empty Patches** | `65` *(`{'LimitsExceeded': 43, 'BadRequestError': 3, 'RepeatedFormatError': 14, 'Submitted': 1, 'BadGatewayError': 4}`)* |
| **Grader Errors / Infra Failures** | `0` / `0` |
| **Total API Calls (`avg/inst`)** | `26,973` (`53.95`) |
| **Total Prompt Tokens** | `1,141,322,250` |
| **Total Completion Tokens (`Reasoning`)** | `14,783,890` (`11,510,244`) |

## Per-Repository Breakdown

| Repository | Resolved | Pass Rate | Empty | Compressed Trajectories |
|---|---:|---:|---:|---|
| `mwaskom__seaborn` | **2 / 2** | **100.00%** | `0` | [`trajectories/mwaskom__seaborn.jsonl.gz`](trajectories/mwaskom__seaborn.jsonl.gz) |
| `pallets__flask` | **1 / 1** | **100.00%** | `0` | [`trajectories/pallets__flask.jsonl.gz`](trajectories/pallets__flask.jsonl.gz) |
| `pytest-dev__pytest` | **17 / 19** | **89.47%** | `1` | [`trajectories/pytest-dev__pytest.jsonl.gz`](trajectories/pytest-dev__pytest.jsonl.gz) |
| `scikit-learn__scikit-learn` | **27 / 32** | **84.38%** | `2` | [`trajectories/scikit-learn__scikit-learn.jsonl.gz`](trajectories/scikit-learn__scikit-learn.jsonl.gz) |
| `django__django` | **174 / 231** | **75.32%** | `24` | [`trajectories/django__django.jsonl.gz`](trajectories/django__django.jsonl.gz) |
| `sphinx-doc__sphinx` | **33 / 44** | **75.00%** | `8` | [`trajectories/sphinx-doc__sphinx.jsonl.gz`](trajectories/sphinx-doc__sphinx.jsonl.gz) |
| `pydata__xarray` | **16 / 22** | **72.73%** | `2` | [`trajectories/pydata__xarray.jsonl.gz`](trajectories/pydata__xarray.jsonl.gz) |
| `astropy__astropy` | **15 / 22** | **68.18%** | `3` | [`trajectories/astropy__astropy.jsonl.gz`](trajectories/astropy__astropy.jsonl.gz) |
| `matplotlib__matplotlib` | **22 / 34** | **64.71%** | `4` | [`trajectories/matplotlib__matplotlib.jsonl.gz`](trajectories/matplotlib__matplotlib.jsonl.gz) |
| `sympy__sympy` | **46 / 75** | **61.33%** | `17` | [`trajectories/sympy__sympy.jsonl.gz`](trajectories/sympy__sympy.jsonl.gz) |
| `psf__requests` | **4 / 8** | **50.00%** | `0` | [`trajectories/psf__requests.jsonl.gz`](trajectories/psf__requests.jsonl.gz) |
| `pylint-dev__pylint` | **3 / 10** | **30.00%** | `4` | [`trajectories/pylint-dev__pylint.jsonl.gz`](trajectories/pylint-dev__pylint.jsonl.gz) |

## Cryptographically Verified Receipts

- [`official_500_summary.json`](official_500_summary.json) — Merged 500-instance official summary + token & exit-status telemetry
- [`wave1_report.json`](wave1_report.json) & [`wave2_report.json`](wave2_report.json) — Raw `swebench 5.0.2` Docker grader summary JSONs
- [`preds.json.gz`](preds.json.gz) — All 500 submitted predictions (`435` non-empty unified diffs + `65` empty)
- [`instance_reports.json.gz`](instance_reports.json.gz) — All `435` verbatim per-instance `swebench 5.0.2` `FAIL_TO_PASS` & `PASS_TO_PASS` test reports
- [`trajectories/`](trajectories/) — All 500 sanitized `mini-swe-agent 2.4.6` full trajectories grouped by repository (every endpoint URL scrubbed)
