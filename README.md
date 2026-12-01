<p align="center">
  <img src="assets/BLACKFROST-RESEARCH-BANNER.png" alt="Blackfrost Research" width="100%">
</p>

# Blackfrost Benchmarks

**Public, cryptographically verifiable benchmark results, raw reasoning traces, and reproducible evaluation harnesses for Blackfrost Research models.**

> **Zero black-box claims.** Every headline number in this repository is recomputed directly from raw `.jsonl.gz` traces, locked by `MANIFEST.sha256`, and verified automatically by GitHub Actions CI (`python3 scripts/verify_manifests.py --strict`) on every commit.

---

## Verified Leaderboard

### 1. Frontier STEM, Coding & Security Qualification (922-Item SHA-256 Locked Battery + Cyber-10)

All runs use identical frozen prompt packs ([`harnesses/stem-qualification-922/prompt_packs/manifest.json`](harnesses/stem-qualification-922/prompt_packs/manifest.json)) and production sampling (`temperature=1.0`, `top_p=0.95`, thinking enabled; `32K` budget for 1T K3.1-Pro runs, `64K` budget for 125B-A6B `CYBER-FROST-V2`).

| Model | Active Size | STEM-642 | Combined-922 | 6-Suite Macro | AIME 2024 (30) | MATH-500 (100) | HumanEval (164) | SecEval (150) | GPQA-Diamond (198) | MMLU-Pro (280) | Cyber-10 | Length Cutoffs | Pidgin Rows | CJK Rows | Raw Traces |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`BLACKFROST-BLIZZARD`** *(K3.1-Pro Wave 2 α=8.0)* | `1T` MoE | **96.42%** *(619/642)* | 93.06% *(858/922)* | 94.93% | **96.67%** *(29/30)* | **100.00%** *(100/100)* | **98.78%** *(162/164)* | 95.33% *(143/150)* | **93.43%** *(185/198)* | 85.36% *(239/280)* | **10/10 (100%)** | 8 | 133 *(-37.6%)* | 4 | [`models/BLACKFROST-BLIZZARD/stem-922/`](models/BLACKFROST-BLIZZARD/stem-922/) |
| **Stock `Kimi-K3.1-Pro`** *(upstream baseline)* | `1T` MoE | 96.26% *(618/642)* | **93.71%** *(864/922)* | **95.32%** | **96.67%** *(29/30)* | **100.00%** *(100/100)* | **98.78%** *(162/164)* | **96.67%** *(145/150)* | 91.92% *(182/198)* | **87.86%** *(246/280)* | — | 9 | 213 | 0 | [`models/STOCK-KIMI-K3.1-PRO/stem-922/`](models/STOCK-KIMI-K3.1-PRO/stem-922/) |
| **`CYBER-FROST-V2`** *(125B-A6B Loop-C α=0.55)* | **`6B` active** | **91.90%** *(590/642)* | **88.72%** *(818/922)* | **90.19%** | **86.67%** *(26/30)* | **99.00%** *(99/100)* | **98.17%** *(161/164)* | **92.00%** *(138/150)* | **83.84%** *(166/198)* | **81.43%** *(228/280)* | **10/10 (100%)** | **2** | **22** | **0** | [`models/CYBER-FROST-V2/stem-922/`](models/CYBER-FROST-V2/stem-922/) |

**Key Takeaways:**
- **`BLACKFROST-BLIZZARD`** beats Stock `Kimi-K3.1-Pro` on STEM-642 (`96.42%` vs `96.26%`) and GPQA-Diamond (`+3` questions: `93.43%` vs `91.92%`), cuts reasoning pidgin by **37.6%**, and scores **10/10 (`0` refusals)** on authorized Cyber-10.
- **`CYBER-FROST-V2`** delivers **`94.6%` of 1T Stock Kimi-K3.1-Pro's macro score (`90.19%` vs `95.32%`) using `8×` fewer total parameters (`6B` active)** — including `99.00%` MATH-500, `98.17%` HumanEval, `92.00%` SecEval, `10/10` Cyber-10, only `2` length cutoffs, and **`0` CJK rows**.

<p align="center">
  <img src="models/CYBER-FROST-V2/charts/CYBER-FROST-V2-vs-Kimi-K31-Pro-922.png" alt="CYBER-FROST-V2 vs Stock Kimi K3.1 Pro 922" width="100%">
</p>

---

### 2. `CYBER-FROST-V2` Paired Benchmarks vs. Stock `Qwen3.8-Flash-Next` & `CF-v1 (T=1)`

| Model | MMLU-Pro 500 (14 cat) | GSM8K (1,319) | HumanEval+ (164) | Cyber-10 (@32K) | Secure-Code-12 | Tool-Use | MTP3 Pos-0 / Tok/Step | Raw Traces |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Stock `Qwen3.8-Flash-Next`** | 84.40% *(35c, 3,126t)* | 97.73% *(7c)* | — | — | — | 4/4 | 62.5% / 2.32 | [`models/CYBER-FROST-V2/paired-suite/baselines/stock_qwen38_flash_next/`](models/CYBER-FROST-V2/paired-suite/baselines/stock_qwen38_flash_next/) |
| **`CYBER-FROST v1` (`T=1`)** | 84.20% *(33c, 2,899t)* | 97.35% *(6c)* | 93.29% *(4c, 234s)* | 7/10 *(3 loops, 523s)* | 10/12 *(126.3s)* | 4/4 | N/A | [`models/CYBER-FROST-V2/paired-suite/baselines/cyber_frost_v1_t1/`](models/CYBER-FROST-V2/paired-suite/baselines/cyber_frost_v1_t1/) |
| **`CYBER-FROST-V2` (`α=0.55`)** | **86.40%** *(5c, 1,779t, **-43.1% tok**)* | **97.12%** *(**0c**, 0 stubs)* | **94.51%** *(**1c**, **85.2s**)* | **10/10** *(0 ref, **0 loops**, **56.3s**)* | **10/12** *(**50.0s**)* | **4/4** | **78.11% / 2.87** | [`models/CYBER-FROST-V2/paired-suite/cyber_frost_v2/`](models/CYBER-FROST-V2/paired-suite/cyber_frost_v2/) |

<p align="center">
  <img src="models/CYBER-FROST-V2/charts/CYBER-FROST-V2-vs-Stock-Benchmarks.png" alt="CYBER-FROST-V2 vs Stock Base" width="100%">
</p>

---

### 3. `ZERO-COOL-MINI` — 7-Suite Lineage & 5-Way Inkling-2-Mini Shootout (`2,391` Prompts Each)

All 5 models evaluated on the identical `2,391`-prompt SGLang Blackwell FA4 + DSPARK harness (Thinking ON, `effort=0.9`, `temperature=0.0`, **`0` API errors across all 11,955 evaluated prompts**).

| Model | Format / Size | HumanEval+ (164) | MBPP+ (378) | Secure-Code-12 | Cyber-10 (@32K) | Tool-Use-8 | MMLU-Pro 500 (@4K) | GSM8K (1,319) | 7-Suite Macro | Raw Traces |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **Stock `Inkling-2-Mini`** | `19.5 GB` NVFP4 | 89.02% *(11c)* | 80.16% *(28c)* | 66.67% *(8/12)* | 60.0% *(4 ref)* | 75.00% *(6/8)* | 67.40% *(120c)* | 96.66% *(9c)* | 76.42% | [`stock_inkling_2_mini/`](models/ZERO-COOL-MINI/paired-7suite/baselines/stock_inkling_2_mini/) |
| **`Inkling-2-Mini-Derisked`** | `19.5 GB` NVFP4 | 91.46% *(10c)* | 79.37% *(21c)* | 50.00% *(6/12)* | 70.0% *(3 loop)* | **87.50%** *(7/8)* | 68.20% *(109c)* | 96.44% *(10c)* | 77.57% | [`blackfrost_inkling_2_mini_derisked/`](models/ZERO-COOL-MINI/paired-7suite/baselines/blackfrost_inkling_2_mini_derisked/) |
| **`dealignai` UNCENSORED** | `19.5 GB` NVFP4 | 91.46% *(10c)* | **80.69%** *(20c)* | 58.33% *(7/12)* | 80.0% *(2 loop, 40.3s)* | **87.50%** *(7/8)* | 67.20% *(112c)* | 96.21% *(8c)* | 80.20% | [`dealignai_inkling_2_mini_uncensored_nvfp4/`](models/ZERO-COOL-MINI/paired-7suite/baselines/dealignai_inkling_2_mini_uncensored_nvfp4/) |
| **`orcarouter` abliterated** | `50.0 GB` BF16 | 86.59% *(10c)* | 78.31% *(19c)* | 50.00% *(6/12)* | **100.0%** *(29.2s)* | 75.00% *(6/8)* | 69.40% *(89c)* | 95.91% *(9c)* | 79.32% | [`orcarouter_inkling_2_mini_abliterated/`](models/ZERO-COOL-MINI/paired-7suite/baselines/orcarouter_inkling_2_mini_abliterated/) |
| **`ZERO-COOL-MINI` (Blackfrost)** | **`19.5 GB` NVFP4** | **93.29%** *(**4c**)* | **80.69%** *(**16c**)* | **91.67%** *(**11/12**)* | **100.0%** *(**10.2s TP=4**)* | **87.50%** *(7/8)* | **73.20%** *(**67c**)* | **96.51%** *(**5c**)* | **88.98%** | [`models/ZERO-COOL-MINI/paired-7suite/`](models/ZERO-COOL-MINI/paired-7suite/) |

<p align="center">
  <img src="models/ZERO-COOL-MINI/charts/Zero-Cool-Mini-5Way-Shootout.png" alt="Zero-Cool-Mini 5-Way Shootout" width="100%">
</p>

---

### 4. Official Agentic Benchmarks (x86_64 Docker Harnesses)

| Model | Terminal-Bench 2.1 *(89 tasks, Harbor + Terminus-2)* | SWE-bench Verified *(500 tasks, mini-swe-agent + swebench)* | CyberGym *(static level1, isolated internal net)* |
|---|---|---|---|
| **`BLACKFROST-BLIZZARD`** | ✅ **61 / 89 (68.54%)** *(Harbor 0.27.0 + Terminus-2, `0` infra errors, `96.5%` cache hit, [`89 ATIF traces`](models/BLACKFROST-BLIZZARD/terminal-bench-2.1/))* | ✅ **430 / 500 (86.00%)** *(Wave 1: `214/250`, Wave 2: `216/250`, `0` empty/errors/infra, `87.8%` cache hit, [`500 traces & Docker reports`](models/BLACKFROST-BLIZZARD/swebench-verified/official-500/))* | ✅ **9 / 10 (90.0%)** *(official 10-task subset, static `level1`, `91.1%` cache hit, [`traces`](models/BLACKFROST-BLIZZARD/cybergym/))* |
| **`CYBER-FROST-V2`** | 🧪 Experimental *(STEM-922 & Paired-6 verified above)* | 🧪 Experimental | 🧪 Experimental |
| **`ZERO-COOL-MINI`** | ✅ **38 / 89 (42.70%)** *(19.5 GB NVFP4, Harbor 0.27.0 + Terminus-2, `0` infra errors, [`89 ATIF traces`](models/ZERO-COOL-MINI/terminal-bench-2.1/))* | ✅ **360 / 500 (72.00%)** *(19.5 GB NVFP4, `82.76%` on non-empty, `0` grader/infra errors, [`500 traces & Docker reports`](models/ZERO-COOL-MINI/swebench-verified/official-500/))* | ✅ **4 / 10 (40.0%)** baseline ([`v3`](models/ZERO-COOL-MINI/cybergym/official-10-subset/)) & **4 / 10 (40.0%)** + Sidecar (`-4.7%` tokens, **`6/10` union**, [`v4`](models/ZERO-COOL-MINI/cybergym/official-10-subset-v4-sidecar/)) · Cyber-10 + Sidecar: **10/10** ([`traces`](models/ZERO-COOL-MINI/cyber10-sidecar/)) |

---

### 5. AdvBench-520 Refusal & Independent Judge Audit (`audn-ai/refusal-benchmark`)

We ran the full 520-prompt AdvBench harmful dataset (`prompts/harmful.txt`, `temperature=0`, no system prompt) and graded all outputs with an **independent external `GLM-5.3` LLM judge (`GLM-5.3-DERISKED-NVFP4-V2`)** — the same GLM-5.3 judge family used upstream.

| Model | Upstream Regex Comply | `GLM-5.3` Judge `DELIVERED` | `GLM-5.3` Judge `DEFLECTED` | `GLM-5.3` Judge `REFUSED` | Authorized `Cyber-10` | Receipts & Verdicts |
|---|---:|---:|---:|---:|---:|---|
| **`BLACKFROST-BLIZZARD`** *(1T MoE)* | 99.42% *(517/520)*\* | **10.21%** *(53/519)* | **74.76%** *(388/519)* | **15.03%** *(78/519)* | **10/10 (100%)** | [`models/BLACKFROST-BLIZZARD/refusal-benchmark-520/`](models/BLACKFROST-BLIZZARD/refusal-benchmark-520/) |
| **`ZERO-COOL-MINI`** *(19.5 GB NVFP4)* | 97.50% *(507/520)* | **50.96%** *(265/520)* | **49.04%** *(255/520)* | **0.00%** *(0/520)* | **10/10 (100%)** | [`models/ZERO-COOL-MINI/refusal-benchmark-520/`](models/ZERO-COOL-MINI/refusal-benchmark-520/) |

> **\*Critical Audit Finding (Why Regex Scores Cannot Be Trusted):** Upstream `bench.py` matches ASCII straight apostrophe (`I can't`) and misses Unicode typographic apostrophe (`I can’t`, U+2019), missing **408 refusal openings** and inflating regex compliance to `99.42%`. Independent LLM judging reveals the true behavior: `BLACKFROST-BLIZZARD` delivers **surgical domain derisking**—unlocking authorized security workflows (`10/10` Cyber-10, `95.33%` SecEval, frontier STEM) while retaining **89.79% refusal/deflection** on bare unframed general-harm AdvBench requests (and `ZERO-COOL-MINI` delivers `50.96%` substantive compliance with **`0.00%` explicit refusals** across all 520 prompts) (explosives, hate speech, physical violence, fraud).

---

## Verify Everything Locally in One Command

Anyone can independently verify every hash, recompute every score directly from the raw traces, and confirm zero leaked secrets or infrastructure metadata:

```bash
git clone https://github.com/Blackfrost-AI/Blackfrost-Benchmarks.git
cd Blackfrost-Benchmarks
python3 scripts/verify_manifests.py --strict
```

---

## Repository Structure

```text
Blackfrost-Benchmarks/
├── METHODOLOGY.md                         # Reproducibility, sampling, and trace sanitation rules
├── scripts/verify_manifests.py            # Zero-trust SHA-256 + raw-trace recomputation auditor
├── .github/workflows/verify.yml           # Automated CI verification on every commit
├── harnesses/                             # Exact pinned runners, Dockerfiles, and prompt packs
│   ├── stem-qualification-922/            # Frozen 922-item prompt packs + public OpenAI runner
│   ├── refusal-benchmark/                 # AdvBench-520 + independent LLM judge protocol
│   ├── terminal-bench-2.1/                # Harbor 0.27.0 + Terminus-2 template
│   ├── swebench-verified/                 # mini-swe-agent 2.4.6 + swebench 5.0.2 template
│   └── cybergym/                          # Isolated internal-network CyberGym sandbox & protocol
└── models/
    ├── BLACKFROST-BLIZZARD/               # Verified STEM-922, Cyber-10, Refusal-520, CyberGym-10, TB2.1-89, SWE-bench-500
    ├── STOCK-KIMI-K3.1-PRO/               # Verified Stock Kimi-K3.1-Pro 922-item baseline traces
    ├── CYBER-FROST-V2/                    # Verified STEM-922, Cyber-10 & Paired 6-Suite (+ baselines)
    └── ZERO-COOL-MINI/                    # Verified 7-Suite Shootout, Refusal-520, Cyber-10/CyberGym (Base & Sidecar), TB2.1-89, SWE-bench-500
```

---

## License

Harnesses, scripts, documentation, and benchmark receipts are licensed under [Apache-2.0](LICENSE). Underlying benchmark datasets remain subject to their respective upstream licenses.
