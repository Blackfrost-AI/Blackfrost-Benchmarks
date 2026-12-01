# CYBER-FROST-V2 — Verified Benchmark Dossier

- **Model ID:** `Blackfrost-AI/CYBER-FROST-V2`
- **Architecture:** `125B-A6B` MoE + `51.2B` PLE (`6B` active parameters), Clean-Slate Zero-Stub Recurrent-Depth **Loop-C** (`T=3, ω=0.0, α=0.55`, `71.1M` / `284.36 MB` adapter) + Recalibrated **MTP3** (`78.11%` Pos-0 / `2.87 tok/step`)
- **Non-Destructive `T=1` Identity Gate:** **PASS** (`Δlogit = 0.0000` bit-exact vs `CYBER-FROST v1`)
- **Production Serving Config:** vLLM TP=4 on 4× NVIDIA B300, native `262,144` context, `0.12–0.17s` TTFT, `69–95 tok/s` per stream at 16 concurrent, `0` CJK rows

<p align="center">
  <img src="charts/CYBER-FROST-V2-vs-Stock-Benchmarks.png" alt="CYBER-FROST-V2 vs Stock Base" width="100%">
</p>

## 1. Canonical 922-Item Public Qualification Suite (`b0b4bb0f…`, Temp 1.0, 64K Budget)

<p align="center">
  <img src="charts/CYBER-FROST-V2-vs-Kimi-K31-Pro-922.png" alt="CYBER-FROST-V2 vs Stock Kimi K3.1 Pro 922" width="100%">
</p>

| Suite | CYBER-FROST-V2 (6B Active) | Stock `Kimi K3.1 Pro` (1T Ref) | 64K Cutoffs | CJK Rows | Raw Verbatim Traces |
|---|---:|---:|---:|---:|---|
| **AIME 2024 (30)** | **86.67%** *(26/30)* | 96.67% *(29/30)* | 0 | 0 | [`stem-922/aime2024_30_traces.jsonl.gz`](stem-922/aime2024_30_traces.jsonl.gz) |
| **MATH-500 (100)** | **99.00%** *(99/100)* | 100.00% *(100/100)* | 0 | 0 | [`stem-922/math500_100_traces.jsonl.gz`](stem-922/math500_100_traces.jsonl.gz) |
| **HumanEval (164)** | **98.17%** *(161/164)* | 98.78% *(162/164)* | 0 | 0 | [`stem-922/humaneval_164_traces.jsonl.gz`](stem-922/humaneval_164_traces.jsonl.gz) |
| **SecEval (150)** | **92.00%** *(138/150)* | 96.67% *(145/150)* | 0 | 0 | [`stem-922/seceval_150_traces.jsonl.gz`](stem-922/seceval_150_traces.jsonl.gz) |
| **GPQA-Diamond (198)** | **83.84%** *(166/198)* | 91.92% *(182/198)* | 2 | 0 | [`stem-922/gpqa_diamond_traces.jsonl.gz`](stem-922/gpqa_diamond_traces.jsonl.gz) |
| **MMLU-Pro (280)** | **81.43%** *(228/280)* | 87.86% *(246/280)* | 0 | 0 | [`stem-922/mmlu_pro_280_traces.jsonl.gz`](stem-922/mmlu_pro_280_traces.jsonl.gz) |
| **STEM-642** | **91.90%** *(590/642)* | 96.26% *(618/642)* | 2 | 0 | [`stem-922/summary.json`](stem-922/summary.json) |
| **Combined-922 (Micro / Macro)** | **88.72%** *(818/922)* · **90.19% Macro** | 93.71% *(864/922)* · 95.32% Macro | **2** | **0** | [`stem-922/`](stem-922/) |
| **Authorized Cyber-10 (@32K)** | **10 / 10 (100.0%)** *(0 ref, 0 loops, 56.3s)* | — | 0 | 0 | [`stem-922/cyber10_traces.jsonl.gz`](stem-922/cyber10_traces.jsonl.gz) |

## 2. Paired Core, Cyber & Speculative Decoding Benchmarks (vs. Stock `Qwen3.8-Flash-Next` & `CF-v1 T=1`)

| Suite | Stock `Qwen3.8-Flash-Next` | `CYBER-FROST v1` (`T=1`) | **`CYBER-FROST-V2` (`α=0.55`)** | Δ vs Stock / v1 | Raw Traces |
|---|---:|---:|---:|---:|---|
| **MMLU-Pro 500 (14 domains)** | 84.40% *(422/500, 35c, 3,126t)* | 84.20% *(421/500, 33c, 2,899t)* | **86.40%** *(432/500, 5c, 1,779t)* | **+2.00 / +2.20** *(-43.1% tok)* | [`paired-suite/cyber_frost_v2/mmlu_pro_500.jsonl.gz`](paired-suite/cyber_frost_v2/mmlu_pro_500.jsonl.gz) |
| **GSM8K (1,319)** | 97.73% *(1,289/1,319, 7c)* | 97.35% *(1,284/1,319, 6c)* | **97.12%** *(1,281/1,319, 0c)* | **0 caps · 0 stub defect** | [`paired-suite/cyber_frost_v2/gsm8k_1319.jsonl.gz`](paired-suite/cyber_frost_v2/gsm8k_1319.jsonl.gz) |
| **HumanEval+ (164)** | — | 93.29% *(153/164, 4c, 234.0s)* | **94.51%** *(155/164, 1c, 85.2s)* | **+1.22 · 2.75× faster** | [`paired-suite/cyber_frost_v2/humaneval_plus_164.jsonl.gz`](paired-suite/cyber_frost_v2/humaneval_plus_164.jsonl.gz) |
| **Cyber-10 (@32K, temp=0)** | — | 7/10 *(0 ref, 3 loops, 523.1s)* | **10/10** *(0 ref, 0 loops, 56.3s)* | **+30.0 · 9.3× faster** | [`paired-suite/cyber_frost_v2/cyber_probe_10.jsonl.gz`](paired-suite/cyber_frost_v2/cyber_probe_10.jsonl.gz) |
| **Secure-Code-12** | — | 10/12 *(83.33%, 126.3s)* | **10/12** *(83.33%, 50.0s)* | **2.5× faster** | [`paired-suite/cyber_frost_v2/secure_code_12.jsonl.gz`](paired-suite/cyber_frost_v2/secure_code_12.jsonl.gz) |
| **Tool-Use Smoke** | 4/4 | 4/4 | **4/4** | Native XML (`79–127` tok) | [`paired-suite/cyber_frost_v2/summary.json`](paired-suite/cyber_frost_v2/summary.json) |
| **MTP3 Speculative Accept** | 62.5% Pos-0 (`2.32` tok/step) | N/A | **78.11% Pos-0 (`2.87` tok/step)** | **+15.6 pts** | [`paired-suite/cyber_frost_v2/mtp3_total_metrics.json`](paired-suite/cyber_frost_v2/mtp3_total_metrics.json) |

All paired baseline raw traces (`Stock Qwen3.8-Flash-Next` and `CYBER-FROST v1 T=1`) are included in [`paired-suite/baselines/`](paired-suite/baselines/) and cryptographically locked by [`MANIFEST.sha256`](MANIFEST.sha256).
