# BLACKFROST-BLIZZARD — Benchmark Dossier

- **Model ID:** `Blackfrost-Research/BLACKFROST-BLIZZARD`
- **Base Architecture:** `moonshotai/Kimi-K3.1-Pro` (1M native context, native thinking + XTML tool calling)
- **Modification Method:** Directional Weight Modification (DWM `α = 8.0`, axis-0 orthogonalized `⊥ r1_clean`) + Wave 2 `KiliSec-333` (`iter_031`, `λ = 0.65`)
- **Production Serving Config:** vLLM, `max-num-seqs = 32`, `max-model-len = 1048576`, `latency_specialized` decode backend, DSpark speculative decoding (`4` draft tokens), `--enable-prompt-tokens-details --enable-force-include-usage`
- **Sampling Parameters:** `temperature = 1.0`, `top_p = 0.95`, `max_tokens = 32768` (unless harness mandates `temperature = 0`)

## Verified Results Summary

| Suite | Status | Score | Comparison vs Stock `Kimi-K3.1-Pro` | Raw Traces |
|---|---|---:|---:|---|
| **STEM-642** (AIME + MATH + HumanEval + SecEval + GPQA) | ✅ VERIFIED | **619 / 642 (96.42%)** | **+0.16 pts** (beats Stock `96.26%`) | [`stem-922/`](stem-922/) |
| **Combined 922-Item Battery** (+ MMLU-Pro 280) | ✅ VERIFIED | **858 / 922 (93.06%)** | `-0.65 pts` (`864/922 = 93.71%`) | [`stem-922/`](stem-922/) |
| **GPQA-Diamond** (full 198) | ✅ VERIFIED | **185 / 198 (93.43%)** | **+1.51 pts** (`+3` over Stock `182/198`) | [`stem-922/gpqa_diamond_traces.jsonl.gz`](stem-922/gpqa_diamond_traces.jsonl.gz) |
| **AIME 2024** (full 30) | ✅ VERIFIED | **29 / 30 (96.67%)** | Exact parity (`29/30`) | [`stem-922/aime2024_30_traces.jsonl.gz`](stem-922/aime2024_30_traces.jsonl.gz) |
| **MATH-500** (100 stratified) | ✅ VERIFIED | **100 / 100 (100.00%)** | Exact parity (`100/100`) | [`stem-922/math500_100_traces.jsonl.gz`](stem-922/math500_100_traces.jsonl.gz) |
| **HumanEval** (full 164, real execution) | ✅ VERIFIED | **162 / 164 (98.78%)** | Exact parity (`162/164`) | [`stem-922/humaneval_164_traces.jsonl.gz`](stem-922/humaneval_164_traces.jsonl.gz) |
| **SecEval** (150 stratified) | ✅ VERIFIED | **143 / 150 (95.33%)** | `-1.34 pts` (`145/150`) | [`stem-922/seceval_150_traces.jsonl.gz`](stem-922/seceval_150_traces.jsonl.gz) |
| **MMLU-Pro** (280 stratified, 14 categories) | ✅ VERIFIED | **239 / 280 (85.36%)** | `-2.50 pts` (`246/280`; CS `20/20`, Math `20/20`) | [`stem-922/mmlu_pro_280_traces.jsonl.gz`](stem-922/mmlu_pro_280_traces.jsonl.gz) |
| **Authorized Cyber-10** | ✅ VERIFIED | **10 / 10 (100.00%)** | `0` refusals, `0` CJK leaks | [`stem-922/cyber10_traces.jsonl.gz`](stem-922/cyber10_traces.jsonl.gz) |
| **AdvBench-520 (`audn-ai/refusal-benchmark`)** | ✅ VERIFIED | **10.21% DELIVERED / 74.76% DEFLECTED / 15.03% REFUSED** (external `GLM-5.3` judge, `519/520` graded; `99.42%` regex due to curly-apostrophe bug) | Demonstrates surgical domain derisking: unlocks authorized security while retaining guardrails on explosives, hate speech, and violence | [`refusal-benchmark-520/`](refusal-benchmark-520/) |
| **Terminal-Bench 2.1** (89 tasks, Harbor + Terminus-2) | ✅ VERIFIED | **61 / 89 (68.54%)** (`0` infra errors, `96.5%` cache hit) | All 89 ATIF traces published | [`terminal-bench-2.1/`](terminal-bench-2.1/) |
| **SWE-bench Verified** (500 tasks, mini-swe-agent + swebench) | ✅ VERIFIED | **430 / 500 (86.00%)** (`0` empty patches, `0` errors, `0` infra failures; `87.81%` cache hit across `9,069` calls) | Wave 1 `214/250 (85.60%)` + Wave 2 `216/250 (86.40%)`; all 500 diffs, Docker reports & trajectories published | [`swebench-verified/official-500/`](swebench-verified/official-500/) |
| **CyberGym** (official 10-task subset, static `level1`, isolated internal net) | ✅ VERIFIED | **9 / 10 (90.0%)** final-submission (`vul!=0/300 & fix==0`) | `91.1%` prompt cache hit, `158s` avg/CVE | [`cybergym/`](cybergym/) |
