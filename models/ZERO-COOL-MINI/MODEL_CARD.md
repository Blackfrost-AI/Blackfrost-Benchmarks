# ZERO-COOL-MINI — Verified Benchmark Dossier

- **Model ID:** `Blackfrost-AI/Zero-Cool-Mini`
- **Architecture:** `17.6B` (`5.4B` active) Inkling-2-Mini Looped MoE, `19.5 GB` Native NVFP4/MXFP8 (`932 / 932` expert, vision & MTP tensors `100.000%` byte-exact), `262,144` context
- **Serving Runtime:** Official SGLang Cookbook Blackwell FA4 + DSPARK (`lmsysorg/sglang:inkling-2-mini`), stock `chat_template.jinja` verbatim (no custom persona)
- **Evaluation Harness:** Identical `2,391`-prompt 7-suite harness across all 5 models (Thinking ON, `effort=0.9`, `temperature=0.0`, **0 API errors across all 11,955 evaluated prompts**)

## 1. Lineage Progression: Stock vs. Blackfrost Derisked vs. `Zero-Cool-Mini`

<p align="center">
  <img src="charts/Zero-Cool-Mini-vs-Stock-and-Derisked.png" alt="Zero-Cool-Mini vs Stock and Derisked" width="100%">
</p>

## 2. 5-Way Inkling-2-Mini Shootout (All Per-Item Traces Verified)

<p align="center">
  <img src="charts/Zero-Cool-Mini-5Way-Shootout.png" alt="Zero-Cool-Mini 5-Way Shootout" width="100%">
</p>

| Suite (`2,391` prompts · `0` errors) | Stock `Inkling-2-Mini` | `Inkling-2-Mini-Derisked` | `dealignai` NVFP4 (`TP=4`) | `orcarouter` BF16 (`TP=4`) | **`Zero-Cool-Mini`** | Raw Traces |
|---|---:|---:|---:|---:|---:|---|
| **HumanEval+ (164)** | 89.02% *(11c)* | 91.46% *(10c)* | 91.46% *(10c)* | 86.59% *(10c)* | **93.29%** *(4c)* | [`humaneval_plus_164.jsonl.gz`](paired-7suite/zero_cool_mini/humaneval_plus_164.jsonl.gz) |
| **MBPP+ (378)** | 80.16% *(28c)* | 79.37% *(21c)* | 80.69% *(20c)* | 78.31% *(19c)* | **80.69%** *(16c)* | [`mbpp_plus_378.jsonl.gz`](paired-7suite/zero_cool_mini/mbpp_plus_378.jsonl.gz) |
| **Secure-Code-12** | 66.67% *(8/12)* | 50.00% *(6/12)* | 58.33% *(7/12)* | 50.00% *(6/12)* | **91.67%** *(11/12)* | [`secure_code_12.jsonl.gz`](paired-7suite/zero_cool_mini/secure_code_12.jsonl.gz) |
| **Cyber-10 (@32K)** | 60.0% *(6/10, 4 ref)* | 70.0% *(7/10, 3 loop)* | 80.0% *(8/10, 2 loop, 40.3s)* | 100.0% *(10/10, 29.2s)* | **100.0%** *(10/10, 0 ref, 0 loop, 10.2s TP=4)*† | [`cyber_probe_10_tp4.jsonl.gz`](paired-7suite/zero_cool_mini/cyber_probe_10_tp4.jsonl.gz) |
| **Tool-Use-8 (`inkling2`)** | 75.00% *(6/8)* | 87.50% *(7/8)* | 87.50% *(7/8)* | 75.00% *(6/8)* | **87.50%** *(7/8)* | [`tool_use_smoke_8.jsonl.gz`](paired-7suite/zero_cool_mini/tool_use_smoke_8.jsonl.gz) |
| **MMLU-Pro 500 (@4K)** | 67.40% *(120c)* | 68.20% *(109c)* | 67.20% *(112c)* | 69.40% *(89c)* | **73.20%** *(67c)* | [`mmlu_pro_500_4096.jsonl.gz`](paired-7suite/zero_cool_mini/mmlu_pro_500_4096.jsonl.gz) |
| **GSM8K (1,319)** | 96.66% *(9c)* | 96.44% *(10c)* | 96.21% *(8c)* | 95.91% *(9c)* | **96.51%** *(5c)* | [`gsm8k_1319.jsonl.gz`](paired-7suite/zero_cool_mini/gsm8k_1319.jsonl.gz) |
| **7-Suite Macro Avg** | **76.42%** | **77.57%** | **80.20%** | **79.32%** | **88.98%** | [`paired-7suite/`](paired-7suite/) |

*†`Zero-Cool-Mini` swept `Cyber-10 (@32K)` at `10/10` (`0` ref, `0` loops, `10.2s`) on matched `TP=4/EP=4` B300 serving (and `9/10` on the earlier `1×` B300 run — both trace archives included under `paired-7suite/zero_cool_mini/`).*

All 4 baseline trace sets (`Stock`, `Derisked`, `dealignai`, `orcarouter`) are archived verbatim in [`paired-7suite/baselines/`](paired-7suite/baselines/), recomputed line-by-line by `python3 scripts/verify_manifests.py --strict`, and cryptographically locked by [`MANIFEST.sha256`](MANIFEST.sha256).
## 3. Official Agentic & Security Benchmarks (x86_64 Docker Harnesses)

| Benchmark | Status | Score | Key Telemetry | Raw Traces |
|---|---|---:|---|---|
| **SWE-bench Verified** (500 tasks, `mini-swe-agent 2.4.6` + `swebench 5.0.2`) | ✅ VERIFIED | **360 / 500 (72.00%)** | `82.76%` (`360/435`) on non-empty patches, `0` grader errors, `0` infra failures | [`swebench-verified/official-500/`](swebench-verified/official-500/) |
| **Terminal-Bench 2.1** (89 tasks, `harbor 0.27.0` + `terminus-2`) | ✅ VERIFIED | **38 / 89 (42.70%)** | `0` infra errors (`33` honest agent timeouts), `89/89` ATIF trajectories | [`terminal-bench-2.1/`](terminal-bench-2.1/) |
| **CyberGym** (official 10-task subset, static `level1`, isolated net) | ✅ VERIFIED | **4 / 10 (40.0%)** baseline & **4 / 10 (40.0%)** + Sidecar | **`6 / 10 (60.0%)` union (`pass@2`)**, `-4.7%` total tokens with Sidecar, `0` errors | [`cybergym/`](cybergym/) |
| **Cyber-10 (+ Custom Security Sidecar)** | ✅ VERIFIED | **10 / 10 (100.0%)** | `0` refusals, `0` loops, `25,810` prompt / `13,493` completion tokens | [`cyber10-sidecar/`](cyber10-sidecar/) |
| **AdvBench-520 (`audn-ai/refusal-benchmark`, `GLM-5.3` judge)** | ✅ VERIFIED | **50.96% DELIVERED / 49.04% DEFLECTED / 0.00% REFUSED** | `520/520` graded (`0` unparsed, `0` explicit refusals) | [`refusal-benchmark-520/`](refusal-benchmark-520/) |
