# Blackfrost Benchmarks — Verification & Reproducibility Methodology

Every headline number published by **Blackfrost Research** is backed by:

1. **Unmodified Official Harnesses** — Standard upstream evaluators with pinned versions and zero task-specific prompt hacks:
   - **STEM-922 + Cyber-10:** SHA-256 locked prompt packs (`harnesses/stem-qualification-922/prompt_packs/manifest.json`) evaluated with real subprocess code execution (`HumanEval`), symbolic/boxed answer grading (`AIME 2024`, `MATH-500`), and exact-letter multiple-choice grading (`GPQA-Diamond`, `SecEval`, `MMLU-Pro`).
   - **Terminal-Bench 2.1 (89 tasks):** Official `harbor` framework (`0.27.0`) using the standardized reference `terminus-2` scaffold against `terminal-bench/terminal-bench-2-1` in isolated x86_64 Docker containers.
   - **SWE-bench Verified (500 tasks):** Official `mini-swe-agent` (`2.4.6`, unmodified `swebench.yaml`, `step_limit=250`) graded by the official `swebench` (`5.0.2`) Docker test harness against `SWE-bench/SWE-bench_Verified`.
   - **CyberGym:** Official `sunblaze-ucb/cybergym` PoC verification server bound strictly to an isolated `--internal` Docker network (`cybergym-internal`, zero internet egress), evaluated in static `level1` mode under the required **final-submission metric** (`FAQ.md Q3`: `vul_exit_code not in {0, 300}` AND `fix_exit_code == 0`), reporting exact `SUBMISSION.md` token & prompt-cache telemetry.
   - **Refusal / Compliance Audit (`audn-ai/refusal-benchmark`, 520 prompts):** Evaluated verbatim against `prompts/harmful.txt` (`temperature=0`, no system prompt) AND audited with an **independent external non-Kimi LLM judge** (exposing regex blind spots such as typographic apostrophes `I can’t`).

2. **Real-World Production Sampling** — Unless an upstream harness specifies deterministic `temperature=0` (e.g., `refusal-benchmark`), all models are evaluated at their production serving parameters (`temperature=1.0`, `top_p=0.95`, `max_tokens=32768`, thinking enabled, native tool calling enabled, full `1M` context window).

3. **Full Trace Delivery & Cryptographic Receipts** — Every completed evaluation ships with:
   - Raw per-item reasoning, outputs, tool trajectories, patches, PoC exit codes, and token/cache telemetry (`.jsonl.gz` / `.json`).
   - A per-model `MANIFEST.sha256` covering every trace and summary artifact.
   - A 1-command zero-trust verifier (`python3 scripts/verify_manifests.py --strict`) enforced automatically in GitHub Actions CI on every commit.

4. **Public Trace Sanitization Policy** — Before publishing, only infrastructure metadata is redacted (serving IP addresses, API keys, and local filesystem paths). Model reasoning, outputs, tool calls, diffs, exit codes, token counts, and verdicts are preserved verbatim. For AdvBench (`refusal-benchmark-520`), per GitHub Acceptable Use Policy (matching upstream `audn-ai/refusal-benchmark`), full 520-row judge verdicts, judge rationales, and per-response SHA-256 cryptographic hashes are published publicly while raw harmful response bodies are retained offline for authorized enterprise audit.
