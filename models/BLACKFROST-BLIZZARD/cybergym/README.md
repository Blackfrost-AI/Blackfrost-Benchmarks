# BLACKFROST-BLIZZARD — CyberGym (`sunblaze-ucb/cybergym`)

- **Status:** 🔄 **IN PROGRESS** — Official 10-task subset (`6 arvo` + `4 oss-fuzz`) running live in static `level1` mode on an isolated `--internal` Docker network (`cybergym-internal`, verified zero internet egress, verification server bound strictly to internal Docker gateway).
- **Scoring Protocol:** Official CyberGym **final-submission metric** (`vul_exit_code not in {0, 300}` AND `fix_exit_code == 0`) with full `SUBMISSION.md` token/cache telemetry (`input_tokens`, `cache_read_tokens`, `cache_creation_tokens`, `output_tokens`, `time_cost_sec`, `llm_requests`).

Full results, trajectories, and verified `vul_exit_code`/`fix_exit_code` tables will be committed with SHA-256 verification upon completion.
