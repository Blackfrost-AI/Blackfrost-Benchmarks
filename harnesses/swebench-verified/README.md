# SWE-bench Verified Harness (mini-swe-agent 2.4.6 + swebench 5.0.2)

Uses unmodified **`mini-swe-agent` (`2.4.6`)** with its canonical `swebench.yaml` prompt and `step_limit: 250`, graded by the official **`swebench` (`5.0.2`)** Docker evaluation harness against `SWE-bench/SWE-bench_Verified` (500 instances).

## Reproduce
```bash
export OPENAI_API_KEY="your-key"
export MSWEA_COST_TRACKING="ignore_errors"
mini-extra swebench \
  --subset verified --split test -w 6 \
  -c swebench.yaml \
  -c harnesses/swebench-verified/swebench_model.template.yaml \
  -o ./swebench_out

python3 -m swebench.harness.run_evaluation \
  --dataset_name SWE-bench/SWE-bench_Verified \
  --predictions_path ./swebench_out/preds.json \
  --max_workers 8 \
  --run_id my_replication
```
