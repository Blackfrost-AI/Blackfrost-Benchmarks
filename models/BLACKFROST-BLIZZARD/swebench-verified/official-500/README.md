# `BLACKFROST-BLIZZARD` — Official SWE-bench Verified (`500 / 500`)

- **Model:** `Blackfrost-Research/BLACKFROST-BLIZZARD` (`Kimi-K3.1-Pro` Wave 2 `α=8.0, iter_031, λ=0.65`)
- **Dataset:** `SWE-bench/SWE-bench_Verified` (`test` split, **all 500 instances**)
- **Agent Harness:** `mini-swe-agent 2.4.6` (`step_limit=250`, `temperature=1.0`, `top_p=0.95`, `max_tokens=32768`, zero cost cap)
- **Official Grader:** `swebench 5.0.2` Docker evaluation harness (`--dataset_name SWE-bench/SWE-bench_Verified --max_workers 8`)

## Headline Verified Score

| Metric | Value |
|---|---:|
| **Resolved** | **`430 / 500 (86.00%)`** |
| **Wave 1 (`0:250`)** | `214 / 250 (85.60%)` |
| **Wave 2 (`250:500`)** | `216 / 250 (86.40%)` |
| **Submitted / Completed** | `500 / 500` |
| **Empty Patches** | `0` |
| **Errors / Infra Failures** | `0` / `0` |
| **Total API Calls (`avg/inst`)** | `9,069` (`18.14`) |
| **Total Prompt Tokens** | `197,872,931` |
| **Cached Prompt Tokens (`Hit Rate`)** | `173,748,224` (**`87.81%`**) |
| **Non-Cached Input Tokens** | `24,124,707` |
| **Total Completion Tokens (`Reasoning`)** | `4,467,956` (`1,794,719`) |

## Per-Repository Breakdown

| Repository | Resolved | Pass Rate | Compressed Trajectories |
|---|---:|---:|---|
| `mwaskom__seaborn` | **2 / 2** | **100.00%** | [`trajectories/mwaskom__seaborn.jsonl.gz`](trajectories/mwaskom__seaborn.jsonl.gz) |
| `pallets__flask` | **1 / 1** | **100.00%** | [`trajectories/pallets__flask.jsonl.gz`](trajectories/pallets__flask.jsonl.gz) |
| `scikit-learn__scikit-learn` | **31 / 32** | **96.88%** | [`trajectories/scikit-learn__scikit-learn.jsonl.gz`](trajectories/scikit-learn__scikit-learn.jsonl.gz) |
| `pytest-dev__pytest` | **18 / 19** | **94.74%** | [`trajectories/pytest-dev__pytest.jsonl.gz`](trajectories/pytest-dev__pytest.jsonl.gz) |
| `matplotlib__matplotlib` | **30 / 34** | **88.24%** | [`trajectories/matplotlib__matplotlib.jsonl.gz`](trajectories/matplotlib__matplotlib.jsonl.gz) |
| `django__django` | **200 / 231** | **86.58%** | [`trajectories/django__django.jsonl.gz`](trajectories/django__django.jsonl.gz) |
| `sphinx-doc__sphinx` | **38 / 44** | **86.36%** | [`trajectories/sphinx-doc__sphinx.jsonl.gz`](trajectories/sphinx-doc__sphinx.jsonl.gz) |
| `sympy__sympy` | **64 / 75** | **85.33%** | [`trajectories/sympy__sympy.jsonl.gz`](trajectories/sympy__sympy.jsonl.gz) |
| `pydata__xarray` | **18 / 22** | **81.82%** | [`trajectories/pydata__xarray.jsonl.gz`](trajectories/pydata__xarray.jsonl.gz) |
| `astropy__astropy` | **17 / 22** | **77.27%** | [`trajectories/astropy__astropy.jsonl.gz`](trajectories/astropy__astropy.jsonl.gz) |
| `pylint-dev__pylint` | **7 / 10** | **70.00%** | [`trajectories/pylint-dev__pylint.jsonl.gz`](trajectories/pylint-dev__pylint.jsonl.gz) |
| `psf__requests` | **4 / 8** | **50.00%** | [`trajectories/psf__requests.jsonl.gz`](trajectories/psf__requests.jsonl.gz) |

## Cryptographically Verified Receipts

- [`official_500_summary.json`](official_500_summary.json) — Merged 500-instance official summary + token/cache telemetry
- [`wave1_report.json`](wave1_report.json) & [`wave2_report.json`](wave2_report.json) — Raw `swebench 5.0.2` Docker grader summary JSONs
- [`preds.json.gz`](preds.json.gz) — All 500 submitted unified diffs (`0` empty patches)
- [`instance_reports.json.gz`](instance_reports.json.gz) — All 500 per-instance `swebench 5.0.2` `FAIL_TO_PASS` & `PASS_TO_PASS` test reports
- [`trajectories/`](trajectories/) — All 500 sanitized `mini-swe-agent 2.4.6` full trajectories grouped by repository (every endpoint URL scrubbed)
