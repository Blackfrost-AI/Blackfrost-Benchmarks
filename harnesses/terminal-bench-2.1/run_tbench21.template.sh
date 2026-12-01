#!/usr/bin/env bash
set -euo pipefail
# Required env: OPENAI_BASE_URL, OPENAI_API_KEY, MODEL (e.g. BLACKFROST-BLIZZARD)
export HOSTED_VLLM_API_KEY="$OPENAI_API_KEY"
export HOSTED_VLLM_API_BASE="$OPENAI_BASE_URL"

harbor run \
  -d terminal-bench/terminal-bench-2-1 \
  -a terminus-2 \
  -m "hosted_vllm/${MODEL}" \
  --base-url "$OPENAI_BASE_URL" \
  --api-key-name HOSTED_VLLM_API_KEY \
  --api-format openai_chat_completions \
  --ak temperature=1.0 \
  --ak 'model_info={"max_input_tokens":1048576,"max_output_tokens":32768,"input_cost_per_token":0.0,"output_cost_per_token":0.0,"cache_creation_input_token_cost":0.0,"cache_read_input_token_cost":0.0}' \
  --ak llm_call_kwargs='{"top_p":0.95,"max_tokens":32768,"timeout":600}' \
  -e docker \
  -n 8 \
  --max-retries 1 \
  -o ./tbench21_runs \
  --job-name "${MODEL}_tbench21" \
  -y
