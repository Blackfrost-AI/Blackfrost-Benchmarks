# STEM-922 + Cyber-10 Qualification Harness

Reproduces our SHA-256 locked 922-item public benchmark battery:
- **AIME 2024** (`30` items, full `HuggingFaceH4/aime_2024`)
- **MATH-500** (`100` items, stratified seed=42 from `HuggingFaceH4/MATH-500`)
- **HumanEval** (`164` items, full `openai/openai_humaneval`, real subprocess pass@1 execution)
- **SecEval** (`150` items, stratified seed=42 single-choice from `XuanwuAI/SecEval`)
- **GPQA-Diamond** (`198` items, full `fingertap/GPQA-Diamond`)
- **MMLU-Pro** (`280` items, stratified 20 × 14 categories, seed=42 from `TIGER-Lab/MMLU-Pro`)

## Reproduce
```bash
export OPENAI_API_KEY="your-key"
python3 harnesses/stem-qualification-922/run_stem_922.py \
  --backend openai \
  --base-url "http://127.0.0.1:8000/v1" \
  --model "BLACKFROST-BLIZZARD" \
  --run-name my_replication \
  --concurrency 8 \
  --temperature 1.0 --top-p 0.95 --max-tokens 32768 --stream
```
