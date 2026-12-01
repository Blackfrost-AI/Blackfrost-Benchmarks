# Terminal-Bench 2.1 Harness (Harbor + Terminus-2)

Uses unmodified **Harbor (`0.27.0`)** with the standardized reference **`terminus-2`** scaffold on the official 89-task **`terminal-bench/terminal-bench-2-1`** dataset in x86_64 Docker containers.

## Reproduce
See `run_tbench21.template.sh`. Set `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `MODEL`, then execute on an x86_64 host with Docker + `docker-compose-v2`.
