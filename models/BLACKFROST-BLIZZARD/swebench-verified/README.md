# BLACKFROST-BLIZZARD — SWE-bench Verified (`SWE-bench/SWE-bench_Verified`)

- **Status:** 🔄 **IN PROGRESS** — Full 500-instance evaluation running live on x86_64 Docker via `mini-swe-agent 2.4.6` (`swebench.yaml`, `step_limit=250`) + official `swebench 5.0.2` Docker grader.
- **Pre-Launch Smoke Verification (PASSED):**
  - `astropy__astropy-12907`: **`RESOLVED`** (`15/15` tests passed, `14` steps, `84.3%` prompt cache hit rate)
  - `astropy__astropy-13033`: `UNRESOLVED` (`20/22` tests passed, `27` steps, `86.2%` prompt cache hit rate)
  - `0` infra failures, `0` empty patches, `0` errors.

Full `preds.json`, official 500-instance `swebench` evaluation report, and compressed trajectories will be committed with SHA-256 verification upon completion.
