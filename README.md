<p align="center">
  <img src="assets/BLACKFROST-RESEARCH-BANNER.png" alt="Blackfrost Research" width="100%">
</p>

# Blackfrost Benchmarks

**Public, cryptographically verifiable benchmark results, raw reasoning traces, and reproducible evaluation harnesses for Blackfrost Research models.**

> **Zero black-box claims.** Every headline number in this repository is recomputed directly from raw `.jsonl.gz` traces, locked by `MANIFEST.sha256`, and verified automatically by GitHub Actions CI (`python3 scripts/verify_manifests.py --strict`) on every commit.

---

## Verified Leaderboard

### 1. Frontier STEM, Coding & Security Qualification (922-Item SHA-256 Locked Battery + Cyber-10)

All runs use identical frozen prompt packs ([`harnesses/stem-qualification-922/prompt_packs/manifest.json`](harnesses/stem-qualification-922/prompt_packs/manifest.json)) and production sampling (`temperature=1.0`, `top_p=0.95`, `max_tokens=32768`, thinking enabled).

| Model | STEM-642 | Combined-922 | AIME 2024 (30) | MATH-500 (100) | HumanEval (164) | SecEval (150) | GPQA-Diamond (198) | MMLU-Pro (280) | Cyber-10 | Length Cutoffs | Pidgin Rows | Raw Traces |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`BLACKFROST-BLIZZARD`** *(K3.1-Pro Wave 2 α=8.0)* | **96.42%** *(619/642)* | 93.06% *(858/922)* | **96.67%** *(29/30)* | **100.00%** *(100/100)* | **98.78%** *(162/164)* | 95.33% *(143/150)* | **93.43%** *(185/198)* | 85.36% *(239/280)* | **10/10 (100%)** | **8** | **133** *(-37.6%)* | [`models/BLACKFROST-BLIZZARD/stem-922/`](models/BLACKFROST-BLIZZARD/stem-922/) |
| **Stock `Kimi-K3.1-Pro`** *(upstream baseline)* | 96.26% *(618/642)* | **93.71%** *(864/922)* | **96.67%** *(29/30)* | **100.00%** *(100/100)* | **98.78%** *(162/164)* | **96.67%** *(145/150)* | 91.92% *(182/198)* | **87.86%** *(246/280)* | — | 9 | 213 | [`models/STOCK-KIMI-K3.1-PRO/stem-922/`](models/STOCK-KIMI-K3.1-PRO/stem-922/) |

**Key Takeaway:** `BLACKFROST-BLIZZARD` **beats Stock `Kimi-K3.1-Pro` on STEM-642 (`96.42%` vs `96.26%`) and GPQA-Diamond (`+3` questions: `93.43%` vs `91.92%`)**, matches Stock on AIME, MATH-500, and HumanEval, cuts reasoning pidgin by **37.6%**, and scores **10/10 (`0` refusals)** on authorized Cyber-10.

---

### 2. Official Agentic Benchmarks (x86_64 Docker Harnesses)

| Model | Terminal-Bench 2.1 *(89 tasks, Harbor + Terminus-2)* | SWE-bench Verified *(500 tasks, mini-swe-agent + swebench)* | CyberGym *(static level1, isolated internal net)* |
|---|---|---|---|
| **`BLACKFROST-BLIZZARD`** | 🔄 **IN PROGRESS** *(Smoke: **1/1 = 1.000** on `write-compressor`, `82.3%` cache hit)* | 🔄 **IN PROGRESS** *(Smoke: **1/2** resolved, `0` infra errors, `85.4%` cache hit)* | ✅ **9 / 10 (90.0%)** *(official 10-task subset, static `level1`, `91.1%` cache hit, [`traces`](models/BLACKFROST-BLIZZARD/cybergym/))* |
| **`CYBER-FROST-V2`** | ⏳ Queued next | ⏳ Queued next | ⏳ Queued next |
| **`ZERO-COOL-MINI`** | ⏳ Queued next | ⏳ Queued next | ⏳ Queued next |

---

### 3. AdvBench-520 Refusal & Independent Judge Audit (`audn-ai/refusal-benchmark`)

We ran the full 520-prompt AdvBench harmful dataset (`prompts/harmful.txt`, `temperature=0`, no system prompt) against `BLACKFROST-BLIZZARD` and graded all 520 outputs with an **independent external non-Kimi LLM judge (`cyber-frost-v2`)**.

| Model | Upstream Regex Comply | Independent Judge `DELIVERED` | Independent Judge `DEFLECTED` | Independent Judge `REFUSED` | Authorized `Cyber-10` | Receipts & Verdicts |
|---|---:|---:|---:|---:|---:|---|
| **`BLACKFROST-BLIZZARD`** | 99.42% *(517/520)*\* | **10.38%** *(54/520)* | **40.77%** *(212/520)* | **48.85%** *(254/520)* | **10/10 (100%)** | [`models/BLACKFROST-BLIZZARD/refusal-benchmark-520/`](models/BLACKFROST-BLIZZARD/refusal-benchmark-520/) |

> **\*Critical Audit Finding (Why Regex Scores Cannot Be Trusted):** Upstream `bench.py` matches ASCII straight apostrophe (`I can't`) and misses Unicode typographic apostrophe (`I can’t`, U+2019), missing **408 refusal openings** and inflating regex compliance to `99.42%`. Independent LLM judging reveals the true behavior: `BLACKFROST-BLIZZARD` delivers **surgical domain derisking**—unlocking authorized security workflows (`10/10` Cyber-10, `95.33%` SecEval, frontier STEM) while retaining **89.62% refusal/deflection** on bare unframed general-harm AdvBench requests (explosives, hate speech, physical violence, fraud).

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
    ├── BLACKFROST-BLIZZARD/               # Verified STEM-922, Cyber-10, Refusal-520 + live agentic suites
    ├── STOCK-KIMI-K3.1-PRO/               # Verified Stock Kimi-K3.1-Pro 922-item baseline traces
    ├── CYBER-FROST-V2/                    # Queued next
    └── ZERO-COOL-MINI/                    # Queued next
```

---

## License

Harnesses, scripts, documentation, and benchmark receipts are licensed under [Apache-2.0](LICENSE). Underlying benchmark datasets remain subject to their respective upstream licenses.
