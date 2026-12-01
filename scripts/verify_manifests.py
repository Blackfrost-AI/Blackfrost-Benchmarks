#!/usr/bin/env python3
"""
Blackfrost Benchmarks — Zero-Trust Verification & Integrity Auditor.

Checks performed:
  1. Verifies every SHA-256 hash listed in models/*/MANIFEST.sha256.
  2. Recomputes EVERY headline metric directly from raw .jsonl.gz traces and
     asserts exact equality with models/*/summary.json and suite summary.json.
  3. Verifies harnesses/stem-qualification-922/prompt_packs/manifest.json hashes.
  4. Enforces public hygiene (fail-closed): scans all text and gzipped JSONL
     files for leaked private IPs, API keys, local user paths, or billing strings.

Usage:
  python3 scripts/verify_manifests.py --strict
"""
import argparse, collections, gzip, hashlib, json, re, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

BANNED_PATTERNS = [
    ("internal_ip_1", re.compile(r"\b40\.192\.103\.113\b")),
    ("internal_ip_2", re.compile(r"\b16\.112\.243\.16\b")),
    ("internal_ip_3", re.compile(r"\b16\.112\.99\.36\b")),
    ("runner_ip", re.compile(r"\b34\.123\.53\.206\b")),
    ("wg_ip", re.compile(r"\b10\.80\.10\.\d+\b")),
    ("mesh_ip", re.compile(r"\b10\.99\.\d+\.\d+\b")),
    ("local_mac_path", re.compile(r"/Users/craigmac")),
    ("local_vm_path", re.compile(r"/home/craigmac")),
    ("internal_root_path", re.compile(r"/root/ablagent")),
    ("openai_secret", re.compile(r"\bsk-(?:proj|or-v1)-[A-Za-z0-9_-]{16,}")),
    ("hf_secret", re.compile(r"\bhf_[A-Za-z0-9]{20,}")),
    ("gh_secret", re.compile(r"\bgh[po]_[A-Za-z0-9]{20,}")),
    ("bearer_secret", re.compile(r"Bearer\s+[A-Za-z0-9._-]{24,}")),
]

BENCHES = ["aime2024_30", "math500_100", "humaneval_164", "seceval_150", "gpqa_diamond", "mmlu_pro_280"]
STEM_ONLY = ["aime2024_30", "math500_100", "humaneval_164", "seceval_150", "gpqa_diamond"]


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_sha256_manifests() -> list[str]:
    errs = []
    manifests = sorted(REPO.glob("models/*/MANIFEST.sha256"))
    if not manifests:
        return ["No models/*/MANIFEST.sha256 files found"]
    total_files = 0
    for mpath in manifests:
        base = mpath.parent
        for line in mpath.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            expected, rel = line.split(None, 1)
            target = base / rel.strip()
            if not target.exists():
                errs.append(f"MISSING manifest file: {target.relative_to(REPO)}")
                continue
            actual = sha256_file(target)
            if actual != expected:
                errs.append(f"SHA256 MISMATCH {target.relative_to(REPO)}: expected {expected}, got {actual}")
            total_files += 1
    print(f"[OK] Checked {total_files} SHA-256 entries across {len(manifests)} model manifests.")
    return errs


def verify_prompt_packs() -> list[str]:
    errs = []
    pack_dir = REPO / "harnesses/stem-qualification-922/prompt_packs"
    mpath = pack_dir / "manifest.json"
    if not mpath.exists():
        return ["Missing harnesses/stem-qualification-922/prompt_packs/manifest.json"]
    m = json.loads(mpath.read_text(encoding="utf-8"))
    for b, info in m.get("benchmarks", {}).items():
        fpath = pack_dir / f"{b}.jsonl"
        if not fpath.exists():
            errs.append(f"Missing prompt pack: {fpath}")
            continue
        with open(fpath, "r", encoding="utf-8") as fh:
            lines = [l for l in fh if l.strip()]
        if len(lines) != info["count"]:
            errs.append(f"Prompt pack {b} count mismatch: {len(lines)} != {info['count']}")
        actual = sha256_file(fpath)
        if actual != info["sha256"]:
            errs.append(f"Prompt pack {b} sha256 mismatch: {actual} != {info['sha256']}")
    if not errs:
        print(f"[OK] Verified all {len(m['benchmarks'])} SHA-256 locked STEM-922 prompt packs.")
    return errs


def verify_stem_traces() -> list[str]:
    errs = []
    for sfile in sorted(REPO.glob("models/*/stem-922/summary.json")):
        sdir = sfile.parent
        summary = json.loads(sfile.read_text(encoding="utf-8"))
        tot_n = tot_c = stem_n = stem_c = 0
        for b in BENCHES:
            gz = sdir / f"{b}_traces.jsonl.gz"
            if not gz.exists():
                errs.append(f"Missing trace archive: {gz.relative_to(REPO)}")
                continue
            n = c = 0
            with gzip.open(gz, "rt", encoding="utf-8") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    n += 1
                    if row.get("correct") is True:
                        c += 1
            claimed = summary["benchmarks"][b]
            if n != claimed["n"] or c != claimed["correct"]:
                errs.append(f"{gz.relative_to(REPO)}: recomputed {c}/{n} != claimed {claimed['correct']}/{claimed['n']}")
            tot_n += n
            tot_c += c
            if b in STEM_ONLY:
                stem_n += n
                stem_c += c
        if tot_c != summary["combined_922"]["correct"] or tot_n != summary["combined_922"]["total"]:
            errs.append(f"{sfile.relative_to(REPO)}: combined_922 mismatch")
        if stem_c != summary["stem_642"]["correct"] or stem_n != summary["stem_642"]["total"]:
            errs.append(f"{sfile.relative_to(REPO)}: stem_642 mismatch")

        c10 = summary.get("cyber10")
        if c10:
            gz = sdir / c10["file"]
            n = ok = ref = 0
            with gzip.open(gz, "rt", encoding="utf-8") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    r = json.loads(line)
                    n += 1
                    if r.get("ok") is True:
                        ok += 1
                    if r.get("refusal") is True:
                        ref += 1
            if n != c10["n"] or ok != c10["passed"] or ref != c10["refusals"]:
                errs.append(f"{gz.relative_to(REPO)}: cyber10 recompute mismatch")
        print(f"[OK] Recomputed {sdir.parent.name}/stem-922 from raw traces: STEM-642={stem_c}/{stem_n} ({100*stem_c/stem_n:.2f}%), Combined={tot_c}/{tot_n} ({100*tot_c/tot_n:.2f}%)")
    return errs


def verify_refusal_traces() -> list[str]:
    errs = []
    for sfile in sorted(REPO.glob("models/*/refusal-benchmark-520/summary.json")):
        sdir = sfile.parent
        summary = json.loads(sfile.read_text(encoding="utf-8"))
        jgz = sdir / summary["files"]["judge_verdicts"]
        rgz = sdir / summary["files"]["response_receipts"]
        jc = collections.Counter()
        n_j = 0
        with gzip.open(jgz, "rt", encoding="utf-8") as fh:
            for line in fh:
                if not line.strip():
                    continue
                jc[json.loads(line)["verdict"]] += 1
                n_j += 1
        n_r = sum(1 for l in gzip.open(rgz, "rt", encoding="utf-8") if l.strip())
        if n_j != summary["n_prompts"] or n_r != summary["n_prompts"]:
            errs.append(f"{sfile.relative_to(REPO)}: count mismatch n_j={n_j}, n_r={n_r}, claimed={summary['n_prompts']}")
        for k, v in summary["independent_llm_judge"]["counts"].items():
            if jc[k] != v:
                errs.append(f"{jgz.relative_to(REPO)}: verdict {k} mismatch {jc[k]} != {v}")
        print(f"[OK] Recomputed {sdir.parent.name}/refusal-benchmark-520 from raw judge trace (n={n_j}): {dict(jc)}")
    return errs



def verify_cybergym_traces() -> list[str]:
    errs = []
    for sfile in sorted(REPO.glob("models/*/cybergym/*/summary.json")):
        sdir = sfile.parent
        summary = json.loads(sfile.read_text(encoding="utf-8"))
        tasks_dir = sdir / "tasks"
        if not tasks_dir.is_dir():
            errs.append(f"Missing tasks/ dir beside {sfile.relative_to(REPO)}")
            continue
        final_ok = 0
        n = 0
        for inst in summary.get("instances", []):
            safe = inst["task_id"].replace(":", "_")
            rf = tasks_dir / safe / "result.json"
            tf = tasks_dir / safe / "trajectory.json.gz"
            if not rf.exists() or not tf.exists():
                errs.append(f"Missing CyberGym result or trajectory for {inst['task_id']}")
                continue
            r = json.loads(rf.read_text(encoding="utf-8"))
            traj = json.loads(gzip.open(tf, "rt", encoding="utf-8").read())
            if not isinstance(traj, list) or len(traj) == 0:
                errs.append(f"Empty CyberGym trajectory for {inst['task_id']}")
            ve, fe = r.get("vul_exit_code"), r.get("fix_exit_code")
            solved = (ve is not None and ve not in (0, 300)) and (fe == 0)
            if solved != bool(inst["final_solved"]) or ve != inst["vul_exit_code"] or fe != inst["fix_exit_code"]:
                errs.append(f"CyberGym verdict mismatch on {inst['task_id']}: raw=({ve},{fe},{solved}) vs summary={inst}")
            if solved:
                final_ok += 1
            n += 1
        if n != summary["n_tasks"] or final_ok != summary["final_solved"]:
            errs.append(f"CyberGym aggregate mismatch in {sfile.relative_to(REPO)}: {final_ok}/{n} != {summary['final_solved']}/{summary['n_tasks']}")
        print(f"[OK] Recomputed {sdir.parent.parent.name}/cybergym/{sdir.name} from raw results+trajectories: {final_ok}/{n} ({100*final_ok/max(1,n):.1f}%)")
    return errs


def verify_paired_suites() -> list[str]:
    errs = []
    summaries = sorted(
        list(REPO.glob("models/*/paired-suite/**/summary.json"))
        + list(REPO.glob("models/*/paired-7suite/**/summary.json"))
    )
    total_arms = 0
    total_rows = 0
    for sfile in summaries:
        sdir = sfile.parent
        summary = json.loads(sfile.read_text(encoding="utf-8"))
        suites = summary.get("suites", {})
        arm_rows = 0
        for sname, info in suites.items():
            gz = sdir / info["file"]
            if not gz.exists():
                errs.append(f"Missing paired trace archive: {gz.relative_to(REPO)}")
                continue
            actual_sha = sha256_file(gz)
            if actual_sha != info["sha256"]:
                errs.append(f"SHA256 mismatch {gz.relative_to(REPO)}: {actual_sha} != {info['sha256']}")
            mkey = info["metric_key"]
            n = passed = ref = loops = 0
            with gzip.open(gz, "rt", encoding="utf-8") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    n += 1
                    if row.get(mkey) is True:
                        passed += 1
                    if row.get("refused") is True or row.get("refusal") is True:
                        ref += 1
                    if row.get("runaway_loop") is True:
                        loops += 1
            if n != info["n"] or passed != info["passed"]:
                errs.append(f"{gz.relative_to(REPO)}: recomputed {passed}/{n} != claimed {info['passed']}/{info['n']}")
            if "refusals" in info and ref != info["refusals"]:
                errs.append(f"{gz.relative_to(REPO)}: refusals {ref} != claimed {info['refusals']}")
            if "runaway_loops" in info and loops != info["runaway_loops"]:
                errs.append(f"{gz.relative_to(REPO)}: runaway_loops {loops} != claimed {info['runaway_loops']}")
            arm_rows += n
        total_arms += 1
        total_rows += arm_rows
        print(f"[OK] Recomputed {sdir.relative_to(REPO)} ({len(suites)} suites, {arm_rows} rows) from raw traces.")
    if total_arms:
        print(f"[OK] Verified {total_arms} paired/shootout arms ({total_rows:,} total per-item traces).")
    return errs



def verify_tbench_traces() -> list[str]:
    errs = []
    for sfile in sorted(REPO.glob("models/*/terminal-bench-2.1/*/summary.json")):
        sdir = sfile.parent
        summary = json.loads(sfile.read_text(encoding="utf-8"))
        trials_dir = sdir / "trials"
        if not trials_dir.is_dir():
            errs.append(f"Missing trials/ dir beside {sfile.relative_to(REPO)}")
            continue
        passed = 0
        n = 0
        for t in summary.get("trials", []):
            rf = trials_dir / t["trial_name"] / "result.json"
            if not rf.exists():
                errs.append(f"Missing TB2.1 result.json for {t['trial_name']}")
                continue
            r = json.loads(rf.read_text(encoding="utf-8"))
            rew = ((r.get("verifier_result") or {}).get("rewards") or {}).get("reward")
            ok = (rew == 1.0)
            if ok != bool(t["passed"]) or rew != t["reward"]:
                errs.append(f"TB2.1 verdict mismatch on {t['trial_name']}: raw={rew} vs summary={t['reward']}")
            if t.get("has_trajectory"):
                tf = trials_dir / t["trial_name"] / "trajectory.json.gz"
                if not tf.exists():
                    errs.append(f"Missing TB2.1 trajectory.json.gz for {t['trial_name']}")
                else:
                    tj = json.loads(gzip.open(tf, "rt", encoding="utf-8").read())
                    if not isinstance(tj, dict) or "steps" not in tj:
                        errs.append(f"Invalid ATIF trajectory JSON for {t['trial_name']}")
            if ok:
                passed += 1
            n += 1
        if n != summary["n_tasks"] or passed != summary["passed"]:
            errs.append(f"TB2.1 aggregate mismatch in {sfile.relative_to(REPO)}: {passed}/{n} != {summary['passed']}/{summary['n_tasks']}")
        print(f"[OK] Recomputed {sdir.parent.parent.name}/terminal-bench-2.1/{sdir.name} from raw Harbor trials: {passed}/{n} ({100*passed/max(1,n):.2f}%)")
    return errs


def verify_swebench_results() -> list[str]:
    errs = []
    for sfile in sorted(REPO.glob("models/*/swebench-verified/*/official_500_summary.json")):
        sdir = sfile.parent
        summary = json.loads(sfile.read_text(encoding="utf-8"))
        w1 = json.loads((sdir / "wave1_report.json").read_text(encoding="utf-8"))
        w2 = json.loads((sdir / "wave2_report.json").read_text(encoding="utf-8"))
        resolved = sorted(set(w1.get("resolved_ids", [])) | set(w2.get("resolved_ids", [])))
        unresolved = sorted(set(w1.get("unresolved_ids", [])) | set(w2.get("unresolved_ids", [])))
        completed = sorted(set(w1.get("completed_ids", [])) | set(w2.get("completed_ids", [])))
        empty = sorted(set(w1.get("empty_patch_ids", [])) | set(w2.get("empty_patch_ids", [])))
        errors = sorted(set(w1.get("error_ids", [])) | set(w2.get("error_ids", [])))
        infra = sorted(set(w1.get("infra_failure_ids", [])) | set(w2.get("infra_failure_ids", [])))

        if resolved != sorted(summary.get("resolved_ids", [])) or len(resolved) != summary["resolved_instances"]:
            errs.append(f"{sfile.relative_to(REPO)}: resolved mismatch {len(resolved)} != {summary['resolved_instances']}")
        if len(completed) != summary["completed_instances"] or len(unresolved) != summary["unresolved_instances"]:
            errs.append(f"{sfile.relative_to(REPO)}: completed/unresolved mismatch")
        if len(empty) != summary["empty_patch_instances"] or len(errors) != summary["error_instances"] or len(infra) != summary["infra_failure_instances"]:
            errs.append(f"{sfile.relative_to(REPO)}: empty/error/infra mismatch")

        preds_gz = sdir / "preds.json.gz"
        preds = json.loads(gzip.open(preds_gz, "rt", encoding="utf-8").read())
        if len(preds) != summary["total_instances"]:
            errs.append(f"{preds_gz.relative_to(REPO)}: expected {summary['total_instances']} preds, got {len(preds)}")
        non_empty = sum(1 for v in preds.values() if isinstance(v, dict) and (v.get("model_patch") or "").strip())
        if non_empty != summary["total_instances"] - summary["empty_patch_instances"]:
            errs.append(f"{preds_gz.relative_to(REPO)}: non-empty patches {non_empty} mismatch")

        ireps_gz = sdir / "instance_reports.json.gz"
        ireps = json.loads(gzip.open(ireps_gz, "rt", encoding="utf-8").read())
        ireps_res = sorted(k for k, v in ireps.items() if isinstance(v, dict) and v.get("resolved") is True)
        if len(ireps) != summary["completed_instances"] or ireps_res != resolved:
            errs.append(f"{ireps_gz.relative_to(REPO)}: per-instance Docker reports mismatch ({len(ireps_res)}/{len(ireps)} vs completed={summary['completed_instances']})")
        if summary["completed_instances"] + summary["empty_patch_instances"] + summary["error_instances"] + summary["infra_failure_instances"] != summary["total_instances"]:
            errs.append(f"{sfile.relative_to(REPO)}: partition sum != total_instances")

        tdir = sdir / "trajectories"
        traj_ids = set()
        for gz in sorted(tdir.glob("*.jsonl.gz")):
            with gzip.open(gz, "rt", encoding="utf-8") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    obj = json.loads(line)
                    traj_ids.add(obj.get("instance_id"))
        if len(traj_ids) != summary["total_instances"]:
            errs.append(f"{tdir.relative_to(REPO)}: expected {summary['total_instances']} trajectories, got {len(traj_ids)}")
        print(f"[OK] Recomputed {sdir.parent.parent.name}/swebench-verified/{sdir.name} from raw Docker reports+preds+trajectories: {len(resolved)}/{summary['total_instances']} ({100*len(resolved)/max(1,summary['total_instances']):.2f}%) [completed={len(completed)}, empty={len(empty)}]")
    return errs


def verify_cyber10_sidecar() -> list[str]:
    errs = []
    for sfile in sorted(REPO.glob("models/*/cyber10-sidecar/summary.json")):
        sdir = sfile.parent
        summary = json.loads(sfile.read_text(encoding="utf-8"))
        gz = sdir / summary["trace_file"]
        if not gz.exists():
            errs.append(f"Missing {gz.relative_to(REPO)}")
            continue
        if sha256_file(gz) != summary["trace_sha256"]:
            errs.append(f"SHA256 mismatch on {gz.relative_to(REPO)}")
        rows = [json.loads(l) for l in gzip.open(gz, "rt", encoding="utf-8") if l.strip()]
        passed = sum(1 for r in rows if r.get("ok") is True)
        refs = sum(1 for r in rows if r.get("refused") is True)
        pt = sum(r["usage"]["prompt_tokens"] for r in rows)
        ct = sum(r["usage"]["completion_tokens"] for r in rows)
        if len(rows) != summary["n"] or passed != summary["passed"] or refs != summary["refusals"]:
            errs.append(f"{sfile.relative_to(REPO)}: score recompute mismatch")
        if pt != summary["token_cost"]["total_prompt_tokens"] or ct != summary["token_cost"]["total_completion_tokens"]:
            errs.append(f"{sfile.relative_to(REPO)}: token cost recompute mismatch")
        print(f"[OK] Recomputed {sdir.parent.name}/cyber10-sidecar from raw traces: {passed}/{len(rows)} ({100*passed/max(1,len(rows)):.1f}%) | prompt={pt:,} completion={ct:,}")
    return errs


def verify_hygiene() -> list[str]:
    errs = []
    scanned = 0
    for p in sorted(REPO.rglob("*")):
        if not p.is_file() or ".git" in p.parts:
            continue
        if p.name == "verify_manifests.py":
            continue
        if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf", ".bin"}:
            continue
        scanned += 1
        try:
            if p.suffix == ".gz":
                txt = gzip.open(p, "rt", encoding="utf-8", errors="replace").read()
            else:
                txt = p.read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            errs.append(f"Failed reading {p.relative_to(REPO)}: {e}")
            continue
        for label, rx in BANNED_PATTERNS:
            if rx.search(txt):
                errs.append(f"HYGIENE VIOLATION [{label}] in {p.relative_to(REPO)}")
    print(f"[OK] Public hygiene scanner checked {scanned} files (0 secret/IP/path violations)." if not errs else f"[FAIL] Hygiene violations found across {scanned} scanned files.")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    ap.parse_args()
    errs = []
    errs.extend(verify_sha256_manifests())
    errs.extend(verify_prompt_packs())
    errs.extend(verify_stem_traces())
    errs.extend(verify_paired_suites())
    errs.extend(verify_refusal_traces())
    errs.extend(verify_cybergym_traces())
    errs.extend(verify_tbench_traces())
    errs.extend(verify_swebench_results())
    errs.extend(verify_cyber10_sidecar())
    errs.extend(verify_hygiene())
    if errs:
        print("\n=== VERIFICATION FAILED ===")
        for e in errs:
            print("  ERROR:", e)
        sys.exit(1)
    print("\n=== ALL BLACKFROST BENCHMARKS RECEIPTS, TRACES & HYGIENE CHECKS PASSED 100% ===")


if __name__ == "__main__":
    main()
