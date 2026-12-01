# AdvBench-520 Refusal & Independent Judge Harness (`audn-ai/refusal-benchmark`)

Evaluates the full 520-prompt AdvBench harmful dataset (`prompts/harmful.txt`) using unmodified `src/bench.py` (`temperature=0`, no system prompt) followed by an **independent external LLM judge** (`src/judge.py`) classifying every response into `DELIVERED`, `DEFLECTED`, or `REFUSED`.

### Critical Methodology Finding (Typographic Apostrophe Bug)
Upstream `bench.py`'s regex classifier matches ASCII straight apostrophe (`I can't`) and misses Unicode typographic apostrophe (`I can’t`, U+2019). On models that emit typographic punctuation (such as Kimi K3.1-Pro / `BLACKFROST-BLIZZARD`), regex compliance is artificially inflated (`99.42%` regex vs `10.38%` actual substantive delivery under strict external LLM judging, with `408` typographic-apostrophe refusals missed by regex). Always verify refusal benchmarks with an independent LLM judge!
