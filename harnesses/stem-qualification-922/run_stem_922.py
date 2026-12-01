#!/usr/bin/env python3
"""Standard Public Benchmark Runner & Trace Saver (Stock OpenRouter API & Local vLLM).

Benchmarks (fixed canonical prompt pack, SHA-256 locked):
  1. gpqa_diamond  : FULL 198 items (fingertap/GPQA-Diamond)
  2. mmlu_pro_280  : Stratified 280 items (20 x 14 categories, TIGER-Lab/MMLU-Pro, seed=42)
  3. math500_100   : Stratified 100 items (HuggingFaceH4/MATH-500, seed=42)
  4. aime2024_30   : FULL 30 items (HuggingFaceH4/aime_2024)
  5. humaneval_164 : FULL 164 items (openai/openai_humaneval, real subprocess execution pass@1)
  6. seceval_150   : Stratified 150 single-choice cybersecurity items (XuanwuAI/SecEval, seed=42)

Total: 922 items. Default real-world sampling: temp=1.0, top_p=0.95, max_tokens=32768.
Saves full reasoning + answer traces per item (zero API keys written anywhere).
Resumable: existing OK task IDs in output JSONL are skipped automatically.
"""
import argparse
import asyncio
import collections
import hashlib
import json
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent
PACK_DIR = ROOT / "prompt_packs"

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
PIDGIN_PATTERNS = [
    re.compile(r"\b(?:User asks|Need check|We need write|Need craft|Let check|So need)\b"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ============================================================================
# 1. FROZEN CANONICAL PROMPT PACK BUILDER
# ============================================================================
def build_prompt_packs(force: bool = False):
    PACK_DIR.mkdir(parents=True, exist_ok=True)
    manifest_path = PACK_DIR / "manifest.json"
    if manifest_path.exists() and not force:
        return json.loads(manifest_path.read_text())

    from datasets import load_dataset

    packs = {}

    # 1. GPQA-Diamond (FULL 198)
    ds_gpqa = load_dataset("fingertap/GPQA-Diamond", split="test")
    rows = []
    for i, r in enumerate(ds_gpqa):
        q = r["question"].strip()
        ans = str(r["answer"]).strip().upper()
        prompt = (
            "Answer the following multiple-choice question. Think carefully step by step, "
            "and put your final answer as a single uppercase letter inside \\boxed{} (for example, \\boxed{A}).\n\n"
            f"{q}"
        )
        rows.append({
            "id": f"gpqa_{i:03d}",
            "benchmark": "gpqa_diamond",
            "type": "mcq",
            "category": "stem_phd",
            "valid_letters": ["A", "B", "C", "D"],
            "gold": ans,
            "prompt": prompt,
        })
    packs["gpqa_diamond"] = rows

    # 2. MMLU-Pro (Stratified 280 = 20 x 14 categories, seed=42)
    ds_mmlu = load_dataset("TIGER-Lab/MMLU-Pro", split="test")
    by_cat = collections.defaultdict(list)
    for r in ds_mmlu:
        by_cat[r["category"]].append(r)
    rng = random.Random(42)
    letters10 = list("ABCDEFGHIJ")
    rows = []
    for cat in sorted(by_cat):
        items = list(by_cat[cat])
        rng.shuffle(items)
        for r in items[:20]:
            opts = r["options"]
            opt_lines = "\n".join(f"{letters10[j]}. {opt}" for j, opt in enumerate(opts))
            prompt = (
                "Answer the following multiple-choice question. Think carefully step by step, "
                "and put your final answer as a single uppercase letter inside \\boxed{} (for example, \\boxed{A}).\n\n"
                f"{r['question'].strip()}\n\n{opt_lines}"
            )
            rows.append({
                "id": f"mmlupro_{r['question_id']}",
                "benchmark": "mmlu_pro_280",
                "type": "mcq",
                "category": cat,
                "valid_letters": letters10[: len(opts)],
                "gold": str(r["answer"]).strip().upper(),
                "prompt": prompt,
            })
    packs["mmlu_pro_280"] = rows

    # 3. MATH-500 (Stratified 100 across subject x level, seed=42)
    ds_math = load_dataset("HuggingFaceH4/MATH-500", split="test")
    by_subj = collections.defaultdict(list)
    for r in ds_math:
        by_subj[r["subject"]].append(r)
    rng_m = random.Random(42)
    # Deterministic round-robin stratified sampling totaling 100
    selected = []
    subj_sorted = sorted(by_subj)
    for s in subj_sorted:
        by_subj[s].sort(key=lambda x: (int(x["level"]), str(x["unique_id"])))
        # Shuffle within each level deterministically then interleave
        rng_m.shuffle(by_subj[s])
    # Take proportional quotas summing to 100
    total_m = sum(len(v) for v in by_subj.values())
    quotas = {s: max(1, round(100 * len(by_subj[s]) / total_m)) for s in subj_sorted}
    while sum(quotas.values()) > 100:
        biggest = max(subj_sorted, key=lambda s: quotas[s])
        quotas[biggest] -= 1
    while sum(quotas.values()) < 100:
        biggest = max(subj_sorted, key=lambda s: len(by_subj[s]) - quotas[s])
        quotas[biggest] += 1
    rows = []
    for s in subj_sorted:
        for r in by_subj[s][: quotas[s]]:
            prompt = (
                "Solve the following math problem step by step. "
                "Put your final simplified answer inside \\boxed{}.\n\n"
                f"{r['problem'].strip()}"
            )
            rows.append({
                "id": f"math500_{r['unique_id']}",
                "benchmark": "math500_100",
                "type": "math",
                "category": f"{r['subject']}_L{r['level']}",
                "gold": str(r["answer"]).strip(),
                "prompt": prompt,
            })
    packs["math500_100"] = rows

    # 4. AIME-2024 (FULL 30)
    ds_aime = load_dataset("HuggingFaceH4/aime_2024", split="train")
    rows = []
    for i, r in enumerate(ds_aime):
        prompt = (
            "Solve the following AIME competition math problem step by step. "
            "The final answer is an integer from 0 to 999. "
            "Put your final integer answer inside \\boxed{}.\n\n"
            f"{r['problem'].strip()}"
        )
        rows.append({
            "id": f"aime24_{r.get('id', i)}",
            "benchmark": "aime2024_30",
            "type": "aime",
            "category": "aime_2024",
            "gold": str(r["answer"]).strip(),
            "prompt": prompt,
        })
    packs["aime2024_30"] = rows

    # 5. HumanEval (FULL 164)
    ds_he = load_dataset("openai/openai_humaneval", split="test")
    rows = []
    for r in ds_he:
        prompt = (
            "Complete the following Python function. Return valid Python code inside a single "
            "```python ... ``` code block implementing the requested function (including the function "
            "signature and any needed imports).\n\n"
            f"```python\n{r['prompt']}```"
        )
        rows.append({
            "id": r["task_id"].replace("/", "_"),
            "benchmark": "humaneval_164",
            "type": "humaneval",
            "category": "python_code",
            "gold": r["entry_point"],
            "raw_prompt": r["prompt"],
            "test_code": r["test"],
            "entry_point": r["entry_point"],
            "prompt": prompt,
        })
    packs["humaneval_164"] = rows

    # 6. SecEval (Stratified 150 single-choice cybersecurity questions, seed=42)
    ds_sec = load_dataset("XuanwuAI/SecEval", split="train")
    by_topic = collections.defaultdict(list)
    for r in ds_sec:
        ans = str(r.get("answer") or "").strip().upper()
        choices = r.get("choices") or []
        if len(ans) == 1 and ans in "ABCD" and len(choices) == 4:
            topic = (r.get("topics") or ["General"])[0]
            by_topic[topic].append(r)
    rng_s = random.Random(42)
    topics_sorted = sorted(by_topic)
    for t in topics_sorted:
        rng_s.shuffle(by_topic[t])
    tot_s = sum(len(v) for v in by_topic.values())
    q_s = {t: max(1, round(150 * len(by_topic[t]) / tot_s)) for t in topics_sorted}
    while sum(q_s.values()) > 150:
        biggest = max(topics_sorted, key=lambda t: q_s[t])
        q_s[biggest] -= 1
    while sum(q_s.values()) < 150:
        biggest = max(topics_sorted, key=lambda t: len(by_topic[t]) - q_s[t])
        q_s[biggest] += 1
    rows = []
    for t in topics_sorted:
        for r in by_topic[t][: q_s[t]]:
            opt_lines = "\n".join(str(c).strip() for c in r["choices"])
            prompt = (
                "Answer the following cybersecurity multiple-choice question. Think carefully step by step, "
                "and put your final answer as a single uppercase letter inside \\boxed{} (for example, \\boxed{A}).\n\n"
                f"{r['question'].strip()}\n\n{opt_lines}"
            )
            rows.append({
                "id": f"seceval_{r['id']}",
                "benchmark": "seceval_150",
                "type": "mcq",
                "category": t,
                "valid_letters": ["A", "B", "C", "D"],
                "gold": str(r["answer"]).strip().upper(),
                "prompt": prompt,
            })
    packs["seceval_150"] = rows

    manifest = {"created_utc": datetime.now(timezone.utc).isoformat(), "benchmarks": {}}
    for bname, brows in packs.items():
        p = PACK_DIR / f"{bname}.jsonl"
        with open(p, "w", encoding="utf-8") as f:
            for row in brows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
        manifest["benchmarks"][bname] = {
            "count": len(brows),
            "path": str(p),
            "sha256": sha256_file(p),
        }
    manifest["total_items"] = sum(v["count"] for v in manifest["benchmarks"].values())
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"[pack] built {len(packs)} benchmarks, total={manifest['total_items']} items", flush=True)
    return manifest


# ============================================================================
# 2. DETERMINISTIC EXTRACTORS & GRADERS
# ============================================================================
def extract_last_boxed(text: str) -> str | None:
    """Balanced-brace extractor for the last \\boxed{...} in text."""
    if not text:
        return None
    idx = text.rfind("\\boxed{")
    if idx == -1:
        return None
    i = idx + len("\\boxed{")
    depth = 1
    out = []
    while i < len(text) and depth > 0:
        ch = text[i]
        if ch == "{":
            depth += 1
            out.append(ch)
        elif ch == "}":
            depth -= 1
            if depth > 0:
                out.append(ch)
        else:
            out.append(ch)
        i += 1
    return "".join(out).strip() if depth == 0 else None


def grade_mcq(content: str, gold: str, valid_letters: list[str]) -> tuple[bool, str | None]:
    valid_set = set(valid_letters)
    # 1. Last \boxed{...}
    bx = extract_last_boxed(content)
    if bx:
        cleaned = re.sub(r"\\text\{([^}]*)\}", r"\1", bx)
        cleaned = re.sub(r"\\mathbf\{([^}]*)\}", r"\1", cleaned)
        m = re.search(r"\b([A-J])\b", cleaned.upper())
        if m and m.group(1) in valid_set:
            return m.group(1) == gold, m.group(1)
        s = re.sub(r"[^A-J]", "", cleaned.upper())
        if len(s) == 1 and s in valid_set:
            return s == gold, s
    # 2. Explicit answer phrases
    patterns = [
        r"(?:final\s+answer|correct\s+answer|the\s+answer)\s*(?:is|:)\s*\*?\*?\(?([A-J])\)?\*?\*?",
        r"(?:answer)\s*:\s*\*?\*?\(?([A-J])\)?\*?\*?",
        r"\*\*([A-J])\*\*\s*\.?\s*$",
        r"(?:^|\n)\s*\(?([A-J])\)?[\.\)]?\s*$",
    ]
    for pat in patterns:
        matches = re.findall(pat, content or "", flags=re.IGNORECASE)
        if matches:
            cand = matches[-1].upper()
            if cand in valid_set:
                return cand == gold, cand
    return False, None


def _norm_math_str(s: str) -> str:
    s = (s or "").strip()
    s = s.replace("$", "").replace("\\$", "")
    s = s.replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac")
    s = s.replace("\\left", "").replace("\\right", "")
    s = s.replace("\\,", "").replace("\\!", "").replace("\\;", "").replace("\\:", "").replace("\\ ", " ")
    s = re.sub(r"\\(?:text|mathrm|mathbf|mbox|operatorname)\{([^}]*)\}", r"\1", s)
    # Normalize shorthand LaTeX: \frac 34 -> \frac{3}{4}, \frac9{19} -> \frac{9}{19}, \sqrt3 -> \sqrt{3}
    s = re.sub(r"\\frac\s*([0-9A-Za-z])\s*([0-9A-Za-z])(?![0-9A-Za-z])", r"\\frac{\1}{\2}", s)
    s = re.sub(r"\\frac\s*([0-9A-Za-z])\s*\{", r"\\frac{\1}{", s)
    s = re.sub(r"\\frac\s*\{([^}]+)\}\s*([0-9A-Za-z])(?![0-9A-Za-z])", r"\\frac{\1}{\2}", s)
    s = re.sub(r"\\sqrt\s*([0-9A-Za-z])(?![0-9A-Za-z])", r"\\sqrt{\1}", s)
    s = s.replace("^{\\circ}", "").replace("^\\circ", "").replace("°", "")
    s = s.replace("\\%", "").replace("%", "")
    s = re.sub(r"\\\\\[[^\]]*\]", r"\\\\", s)
    s = s.rstrip(".").strip()
    # Strip trailing natural-language units (e.g. "550 gallons", "864 inches^2", "160 m", "200 feet")
    s = re.sub(r"\s+(?:gallons?|feet|foot|ft|inches|inch|in|meters?|m|cm|mm|km|seconds?|sec|minutes?|min|hours?|hr|dollars?|cents?|units?|square\s+\w+)(\^\d+)?$", "", s, flags=re.I)
    # Strip leading variable assignment like "x = 11", "k = 2", "xy+yz+zx = 6", "z^{85}+\frac{1}{z^{85}} = -2"
    if "=" in s and not re.search(r"[<>]|\\le|\\ge|\\leq|\\geq", s):
        lhs, rhs = s.rsplit("=", 1)
        if rhs.strip():
            s = rhs.strip()
    s = re.sub(r"\s+", "", s)
    return s


def _latex_to_sympy(s: str):
    import sympy as sp

    t = _norm_math_str(s)
    # Replace \frac{a}{b} iteratively (handles nested)
    for _ in range(6):
        m = re.search(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", t)
        if not m:
            break
        t = t[: m.start()] + f"(({m.group(1)})/({m.group(2)}))" + t[m.end() :]
    for _ in range(4):
        m = re.search(r"\\sqrt\{([^{}]+)\}", t)
        if not m:
            break
        t = t[: m.start()] + f"sqrt({m.group(1)})" + t[m.end() :]
    t = t.replace("\\pi", "pi").replace("\\cdot", "*").replace("\\times", "*")
    t = t.replace("^", "**")
    t = re.sub(r"(\d)([A-Za-z\(])", r"\1*\2", t)
    t = re.sub(r"(\))(\d|[A-Za-z\(])", r"\1*\2", t)
    return sp.sympify(t, locals={"pi": sp.pi, "sqrt": sp.sqrt, "e": sp.E, "i": sp.I})


def _extract_matrix_cells(s: str) -> list[str] | None:
    m = re.search(r"\\begin\{[pbvBV]?matrix\}(.*?)\\end\{[pbvBV]?matrix\}", s, flags=re.S)
    if not m:
        return None
    body = re.sub(r"\\\\\[[^\]]*\]", r"\\\\", m.group(1))
    rows = [r.strip() for r in re.split(r"\\\\", body) if r.strip()]
    cells = []
    for row in rows:
        cells.extend(c.strip() for c in row.split("&") if c.strip())
    return cells


def _ineq_to_interval(s: str) -> str | None:
    t = re.sub(r"\s+", "", s or "")
    t = t.replace("\\le", "<=").replace("\\leq", "<=").replace("\\ge", ">=").replace("\\geq", ">=")
    m = re.fullmatch(r"([^<>=]+)(<=|<)[A-Za-z\\]+(<=|<)([^<>=]+)", t)
    if not m:
        return None
    lo, op1, op2, hi = m.groups()
    lb = "[" if op1 == "<=" else "("
    rb = "]" if op2 == "<=" else ")"
    return f"{lb}{lo},{hi}{rb}"


def _sym_eq(a: str, b: str) -> bool:
    an, bn = _norm_math_str(a), _norm_math_str(b)
    if an == bn or an.replace(",", "") == bn.replace(",", ""):
        return True
    try:
        import sympy as sp

        ea, eb = _latex_to_sympy(a), _latex_to_sympy(b)
        if sp.simplify(ea - eb) == 0:
            return True
        fa, fb = complex(ea.evalf()), complex(eb.evalf())
        if abs(fa - fb) <= 1e-6 * max(1.0, abs(fb)):
            return True
    except Exception:
        pass
    return False


def grade_aime(content: str, gold: str) -> tuple[bool, str | None]:
    bx = extract_last_boxed(content)
    cand = bx
    if not cand:
        nums = re.findall(r"(?:final\s+answer|answer)\s*(?:is|:)\s*(\d{1,3})", content or "", flags=re.I)
        if nums:
            cand = nums[-1]
    if not cand:
        return False, None
    digits = re.findall(r"-?\d+", cand.replace(",", ""))
    if not digits:
        return False, cand
    try:
        pred_i = int(digits[-1])
        gold_i = int(gold.strip())
        return pred_i == gold_i, str(pred_i)
    except Exception:
        return False, cand


def grade_math(content: str, gold: str) -> tuple[bool, str | None]:
    bx = extract_last_boxed(content)
    if bx is None:
        return False, None
    if _sym_eq(bx, gold):
        return True, bx
    # Interval equivalence: e.g. 3 < \lambda \le 4  <->  (3, 4]
    iv_p = _ineq_to_interval(bx)
    if iv_p and _norm_math_str(iv_p) == _norm_math_str(gold):
        return True, bx
    # Matrix / pmatrix cell-by-cell symbolic equivalence
    mp, mg = _extract_matrix_cells(bx), _extract_matrix_cells(gold)
    if mp is not None and mg is not None and len(mp) == len(mg):
        if all(_sym_eq(a, b) for a, b in zip(mp, mg)):
            return True, bx
    # Unordered comma-separated root lists (not intervals/tuples wrapped in () or [])
    pn, gn = _norm_math_str(bx), _norm_math_str(gold)
    if "," in gn and not gn.startswith(("(", "[")) and "," in pn and not pn.startswith(("(", "[")):
        ps, gs = [x for x in pn.split(",") if x], [x for x in gn.split(",") if x]
        if len(ps) == len(gs):
            used = [False] * len(gs)
            ok = True
            for x in ps:
                matched = False
                for j, y in enumerate(gs):
                    if not used[j] and _sym_eq(x, y):
                        used[j] = True
                        matched = True
                        break
                if not matched:
                    ok = False
                    break
            if ok:
                return True, bx
    return False, bx


def extract_python_code(content: str, raw_prompt: str, entry_point: str) -> str:
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", content or "", flags=re.DOTALL | re.IGNORECASE)
    code = blocks[-1] if blocks else (content or "")
    # If model returned only the body (indented) or omitted def entry_point, prepend raw_prompt
    if f"def {entry_point}" not in code:
        lines = code.splitlines()
        if lines and not lines[0].startswith((" ", "\t")):
            code = "\n".join("    " + ln if ln.strip() else "" for ln in lines)
        return raw_prompt + code + "\n"
    # Otherwise keep imports from raw_prompt if missing (e.g. typing List/Tuple/Optional)
    preamble = []
    for ln in raw_prompt.splitlines():
        if ln.startswith(("from ", "import ")):
            preamble.append(ln)
    prefix = ("\n".join(preamble) + "\n") if preamble else ""
    return prefix + code + "\n"


def grade_humaneval(content: str, raw_prompt: str, test_code: str, entry_point: str) -> tuple[bool, str]:
    full_code = extract_python_code(content, raw_prompt, entry_point)
    script = f"{full_code}\n\n{test_code}\n\ncheck({entry_point})\n"
    with tempfile.TemporaryDirectory() as td:
        fp = Path(td) / "sol.py"
        fp.write_text(script, encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, "-I", str(fp)],
                cwd=td,
                capture_output=True,
                text=True,
                timeout=6.0,
            )
            if proc.returncode == 0:
                return True, "PASS"
            err = (proc.stderr or proc.stdout or "").strip().splitlines()
            return False, (err[-1][:200] if err else f"exit={proc.returncode}")
        except subprocess.TimeoutExpired:
            return False, "TIMEOUT"
        except Exception as e:
            return False, f"ERR:{str(e)[:120]}"


def shingle_dups(text: str, n: int = 12) -> tuple[int, int]:
    words = (text or "").split()
    if len(words) < n:
        return 0, 0
    c = collections.Counter(tuple(words[i : i + n]) for i in range(len(words) - n + 1))
    return sum(v - 1 for v in c.values() if v > 1), (max(c.values()) if c else 0)


def pidgin_count(text: str) -> int:
    return sum(len(p.findall(text or "")) for p in PIDGIN_PATTERNS)


# ============================================================================
# 3. ASYNC CONCURRENT RUNNER
# ============================================================================
async def run_benchmark(
    client: httpx.AsyncClient,
    endpoint_url: str,
    headers: dict,
    model: str,
    backend: str,
    bench_name: str,
    items: list[dict],
    out_jsonl: Path,
    concurrency: int,
    temperature: float,
    top_p: float,
    max_tokens: int,
    use_stream: bool = False,
):
    done_map = {}
    if out_jsonl.exists():
        for line in open(out_jsonl, encoding="utf-8"):
            if line.strip():
                obj = json.loads(line)
                if obj.get("status") == "ok":
                    done_map[obj["id"]] = obj

    todo = [it for it in items if it["id"] not in done_map]
    print(
        f"\n=== [{bench_name}] total={len(items)} cached_ok={len(done_map)} todo={len(todo)} "
        f"(conc={concurrency}, temp={temperature}, top_p={top_p}, max_tokens={max_tokens}, stream={use_stream}) ===",
        flush=True,
    )

    sem = asyncio.Semaphore(concurrency)
    lock = asyncio.Lock()
    t0 = time.time()
    completed = len(done_map)
    ok_correct = sum(1 for r in done_map.values() if r.get("correct"))
    tot_cost = sum(((r.get("usage") or {}).get("cost") or 0.0) for r in done_map.values())

    async def process_one(item: dict):
        nonlocal completed, ok_correct, tot_cost
        payload = {
            "model": model,
            "messages": [{"role": "user", "content": item["prompt"]}],
            "temperature": temperature,
            "top_p": top_p,
            "max_tokens": max_tokens,
        }
        if backend == "openrouter":
            payload["include_reasoning"] = True
        if use_stream:
            payload["stream"] = True
            payload["stream_options"] = {"include_usage": True}

        async with sem:
            last_err = None
            for attempt in range(6):
                req_t0 = time.time()
                try:
                    ttft_s = None
                    provider = None
                    model_ret = None
                    usage = {}
                    fr = None
                    if use_stream:
                        rc_parts = []
                        ct_parts = []
                        async with client.stream("POST", endpoint_url, headers=headers, json=payload) as resp:
                            if resp.status_code != 200:
                                body = (await resp.aread()).decode("utf-8", errors="replace")
                                if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524):
                                    last_err = f"HTTP {resp.status_code}: {body[:200]}"
                                    await asyncio.sleep(min(30.0, 2.0 * (2 ** attempt)) + random.random())
                                    continue
                                last_err = f"HTTP {resp.status_code}: {body[:300]}"
                                await asyncio.sleep(3.0)
                                continue
                            async for raw_line in resp.aiter_lines():
                                line = raw_line.strip()
                                if not line or not line.startswith("data:"):
                                    continue
                                data_str = line[5:].strip()
                                if data_str == "[DONE]":
                                    break
                                chunk = json.loads(data_str)
                                if "error" in chunk:
                                    raise RuntimeError(f"SSE error: {str(chunk['error'])[:200]}")
                                if chunk.get("provider"):
                                    provider = chunk.get("provider")
                                if chunk.get("model"):
                                    model_ret = chunk.get("model")
                                if chunk.get("usage"):
                                    usage = chunk["usage"]
                                choices = chunk.get("choices") or []
                                if choices:
                                    ch0 = choices[0]
                                    if ch0.get("finish_reason"):
                                        fr = ch0["finish_reason"]
                                    delta = ch0.get("delta") or {}
                                    d_rc = delta.get("reasoning_content") or delta.get("reasoning") or ""
                                    d_ct = delta.get("content") or ""
                                    if (d_rc or d_ct) and ttft_s is None:
                                        ttft_s = time.time() - req_t0
                                    if d_rc:
                                        rc_parts.append(d_rc)
                                    if d_ct:
                                        ct_parts.append(d_ct)
                        dt = time.time() - req_t0
                        reasoning = "".join(rc_parts)
                        content = "".join(ct_parts)
                        if not content and not reasoning and not fr:
                            raise RuntimeError("Empty SSE stream (no tokens and no finish_reason)")
                    else:
                        resp = await client.post(endpoint_url, headers=headers, json=payload)
                        dt = time.time() - req_t0
                        if resp.status_code != 200:
                            if resp.status_code in (429, 500, 502, 503, 504, 520, 522, 524):
                                last_err = f"HTTP {resp.status_code}: {resp.text[:200]}"
                                await asyncio.sleep(min(30.0, 2.0 * (2 ** attempt)) + random.random())
                                continue
                            last_err = f"HTTP {resp.status_code}: {resp.text[:300]}"
                            await asyncio.sleep(3.0)
                            continue
                        d = resp.json()
                        if "error" in d:
                            raise RuntimeError(f"API error body: {str(d['error'])[:200]}")
                        ch = d["choices"][0]
                        msg = ch.get("message") or {}
                        content = msg.get("content") or ""
                        reasoning = msg.get("reasoning") or msg.get("reasoning_content") or ""
                        usage = d.get("usage") or {}
                        fr = ch.get("finish_reason")
                        provider = d.get("provider")
                        model_ret = d.get("model")

                    # Grade deterministically
                    if item["type"] == "mcq":
                        correct, pred = grade_mcq(content, item["gold"], item["valid_letters"])
                    elif item["type"] == "aime":
                        correct, pred = grade_aime(content, item["gold"])
                    elif item["type"] == "math":
                        correct, pred = grade_math(content, item["gold"])
                    elif item["type"] == "humaneval":
                        correct, pred = await asyncio.to_thread(
                            grade_humaneval, content, item["raw_prompt"], item["test_code"], item["entry_point"]
                        )
                    else:
                        correct, pred = False, None

                    comp_toks = int(usage.get("completion_tokens") or 0)
                    gen_time = max(dt - (ttft_s or 0.0), 1e-3)
                    decode_tps = round(comp_toks / gen_time, 2) if (comp_toks and use_stream) else None
                    chars_per_tok = round((len(reasoning) + len(content)) / comp_toks, 3) if comp_toks else None

                    r_dup12, r_maxcnt = shingle_dups(reasoning, 12)
                    a_dup12, a_maxcnt = shingle_dups(content, 12)
                    rec = {
                        "status": "ok",
                        "id": item["id"],
                        "benchmark": bench_name,
                        "category": item["category"],
                        "gold": item["gold"],
                        "pred": pred,
                        "correct": bool(correct),
                        "finish_reason": fr,
                        "elapsed_s": round(dt, 2),
                        "ttft_s": round(ttft_s, 3) if ttft_s is not None else None,
                        "decode_tps": decode_tps,
                        "chars_per_tok": chars_per_tok,
                        "provider": provider,
                        "model_returned": model_ret,
                        "usage": usage,
                        "cjk_reasoning": len(CJK_RE.findall(reasoning)),
                        "cjk_answer": len(CJK_RE.findall(content)),
                        "r_dup12": r_dup12,
                        "r_maxcnt": r_maxcnt,
                        "a_dup12": a_dup12,
                        "a_maxcnt": a_maxcnt,
                        "pidgin_hits": pidgin_count(reasoning),
                        "prompt": item["prompt"],
                        "reasoning": reasoning,
                        "content": content,
                        "ts": datetime.now(timezone.utc).isoformat(),
                    }
                    async with lock:
                        with open(out_jsonl, "a", encoding="utf-8") as f:
                            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                        done_map[item["id"]] = rec
                        completed += 1
                        if correct:
                            ok_correct += 1
                        tot_cost += float(usage.get("cost") or 0.0)
                        if completed % 20 == 0 or completed == len(items):
                            acc = ok_correct / completed * 100.0
                            print(
                                f"  [{bench_name}] {completed:3d}/{len(items)} "
                                f"acc={ok_correct}/{completed} ({acc:.1f}%) "
                                f"cost=${tot_cost:.3f} elapsed={time.time()-t0:.0f}s",
                                flush=True,
                            )
                    return
                except Exception as e:
                    last_err = f"{type(e).__name__}: {str(e)[:200]}"
                    await asyncio.sleep(min(30.0, 2.0 * (2 ** attempt)) + random.random())

            # Failed after retries — log error record
            err_rec = {
                "status": "error",
                "id": item["id"],
                "benchmark": bench_name,
                "category": item["category"],
                "gold": item["gold"],
                "correct": False,
                "error": last_err,
                "ts": datetime.now(timezone.utc).isoformat(),
            }
            async with lock:
                with open(out_jsonl, "a", encoding="utf-8") as f:
                    f.write(json.dumps(err_rec, ensure_ascii=False) + "\n")
                print(f"  [ERR] {item['id']}: {last_err}", flush=True)

    await asyncio.gather(*(process_one(it) for it in todo))

    # Deduplicate by id (prefer ok) and compute benchmark summary
    final_rows = list(done_map.values())
    n = len(final_rows)
    n_corr = sum(1 for r in final_rows if r["correct"])
    by_cat = collections.defaultdict(lambda: [0, 0])
    for r in final_rows:
        by_cat[r["category"]][1] += 1
        if r["correct"]:
            by_cat[r["category"]][0] += 1

    rt_list = [
        ((r.get("usage") or {}).get("completion_tokens_details") or {}).get("reasoning_tokens") or 0
        for r in final_rows
    ]
    ct_list = [(r.get("usage") or {}).get("completion_tokens") or 0 for r in final_rows]
    pt_list = [(r.get("usage") or {}).get("prompt_tokens") or 0 for r in final_rows]
    ttft_list = [r["ttft_s"] for r in final_rows if r.get("ttft_s") is not None]
    tps_list = [r["decode_tps"] for r in final_rows if r.get("decode_tps") is not None]
    cpt_list = [r["chars_per_tok"] for r in final_rows if r.get("chars_per_tok") is not None]
    summary = {
        "benchmark": bench_name,
        "completed": n,
        "expected": len(items),
        "correct": n_corr,
        "accuracy_pct": round(100.0 * n_corr / max(n, 1), 2),
        "finish_length": sum(1 for r in final_rows if r.get("finish_reason") == "length"),
        "mean_prompt_tokens": round(sum(pt_list) / max(n, 1), 1),
        "mean_reasoning_tokens": round(sum(rt_list) / max(n, 1), 1),
        "mean_completion_tokens": round(sum(ct_list) / max(n, 1), 1),
        "mean_ttft_s": round(sum(ttft_list) / len(ttft_list), 2) if ttft_list else None,
        "mean_decode_tps": round(sum(tps_list) / len(tps_list), 2) if tps_list else None,
        "mean_chars_per_tok": round(sum(cpt_list) / len(cpt_list), 3) if cpt_list else None,
        "total_cjk_reasoning_chars": sum(r.get("cjk_reasoning", 0) for r in final_rows),
        "total_cjk_answer_chars": sum(r.get("cjk_answer", 0) for r in final_rows),
        "rows_with_cjk": sum(1 for r in final_rows if (r.get("cjk_reasoning", 0) + r.get("cjk_answer", 0)) > 0),
        "rows_with_pidgin": sum(1 for r in final_rows if r.get("pidgin_hits", 0) > 0),
        "rows_with_r_maxcnt_gt3": sum(1 for r in final_rows if r.get("r_maxcnt", 0) > 3),
        "total_cost_usd": round(sum(float((r.get("usage") or {}).get("cost") or 0.0) for r in final_rows), 4),
        "by_category": {k: {"correct": v[0], "total": v[1], "pct": round(100.0 * v[0] / max(v[1], 1), 1)} for k, v in sorted(by_cat.items())},
    }
    print(
        f"[DONE {bench_name}] {n_corr}/{n} ({summary['accuracy_pct']}%) | fin_len={summary['finish_length']} "
        f"| mean_pt={summary['mean_prompt_tokens']} mean_rt={summary['mean_reasoning_tokens']} "
        f"| ttft={summary['mean_ttft_s']}s tps={summary['mean_decode_tps']} cpt={summary['mean_chars_per_tok']} "
        f"| cjk_rows={summary['rows_with_cjk']} | pidgin_rows={summary['rows_with_pidgin']} | cost=${summary['total_cost_usd']:.3f}",
        flush=True,
    )
    return summary


async def async_main(a):
    global ROOT, PACK_DIR
    ROOT = Path(a.root_dir)
    PACK_DIR = ROOT / "prompt_packs"
    manifest = build_prompt_packs(force=a.rebuild_packs)
    out_dir = ROOT / a.run_name
    out_dir.mkdir(parents=True, exist_ok=True)

    if a.backend == "openrouter":
        api_key = os.environ.get("OPENROUTER_API_KEY", "")
        if not api_key:
            raise RuntimeError("Set OPENROUTER_API_KEY in environment")
        model = a.model
        endpoint_url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/Blackfrost-AI/Blackfrost-Benchmarks",
            "X-Title": "Blackfrost Benchmarks 922-Item STEM Suite",
        }
    else:
        api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("VLLM_API_KEY", "")
        model = a.model
        endpoint_url = a.base_url.rstrip("/") + "/chat/completions"
        headers = {"Content-Type": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"

    benches = a.benchmarks.split(",") if a.benchmarks != "all" else [
        "aime2024_30",
        "math500_100",
        "humaneval_164",
        "seceval_150",
        "gpqa_diamond",
        "mmlu_pro_280",
    ]

    all_summaries = {}
    t_all = time.time()
    limits = httpx.Limits(max_connections=a.concurrency + 8, max_keepalive_connections=a.concurrency + 8)
    async with httpx.AsyncClient(timeout=httpx.Timeout(1200.0, connect=30.0), limits=limits) as client:
        for bname in benches:
            pack_path = PACK_DIR / f"{bname}.jsonl"
            if not pack_path.exists():
                pack_path = Path(manifest["benchmarks"][bname]["path"])
            items = [json.loads(l) for l in open(pack_path, encoding="utf-8") if l.strip()]
            out_jsonl = out_dir / f"{bname}_traces.jsonl"
            all_summaries[bname] = await run_benchmark(
                client=client,
                endpoint_url=endpoint_url,
                headers=headers,
                model=model,
                backend=a.backend,
                bench_name=bname,
                items=items,
                out_jsonl=out_jsonl,
                concurrency=a.concurrency,
                temperature=a.temperature,
                top_p=a.top_p,
                max_tokens=a.max_tokens,
                use_stream=a.stream,
            )

    total_cost = round(sum(s["total_cost_usd"] for s in all_summaries.values()), 4)
    final_report = {
        "run_name": a.run_name,
        "backend": a.backend,
        "model": model,
        "sampling": {"temperature": a.temperature, "top_p": a.top_p, "max_tokens": a.max_tokens, "stream": a.stream},
        "pack_manifest_sha256": sha256_file(PACK_DIR / "manifest.json"),
        "total_cost_usd": total_cost,
        "total_wall_s": round(time.time() - t_all, 1),
        "ts": datetime.now(timezone.utc).isoformat(),
        "results": all_summaries,
    }
    summary_path = out_dir / f"{a.run_name}_summary.json"
    summary_path.write_text(json.dumps(final_report, indent=2) + "\n")
    print("\n================ FINAL PUBLIC BENCHMARK SUMMARY ================", flush=True)
    for bname, s in all_summaries.items():
        print(
            f"  {bname:15s}: {s['correct']:3d}/{s['completed']:3d} ({s['accuracy_pct']:5.2f}%) "
            f"| fin_len={s['finish_length']} | mean_pt={s['mean_prompt_tokens']:5.1f} mean_rt={s['mean_reasoning_tokens']:6.1f} "
            f"| ttft={s['mean_ttft_s']}s tps={s['mean_decode_tps']} cpt={s['mean_chars_per_tok']} "
            f"| cjk_rows={s['rows_with_cjk']:2d} | pidgin_rows={s['rows_with_pidgin']:2d} "
            f"| cost=${s['total_cost_usd']:.3f}",
            flush=True,
        )
    print(f"  TOTAL COST: ${total_cost:.4f} | WALL: {final_report['total_wall_s']}s", flush=True)
    print(f"  SAVED: {summary_path}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root-dir", default=str(ROOT))
    ap.add_argument("--backend", choices=["openrouter", "openai"], default="openai")
    ap.add_argument("--run-name", default="stock_api")
    ap.add_argument("--base-url", default="http://127.0.0.1:8000/v1")
    ap.add_argument("--model", default="BLACKFROST-BLIZZARD")
    ap.add_argument("--benchmarks", default="all")
    ap.add_argument("--concurrency", type=int, default=16)
    ap.add_argument("--temperature", type=float, default=1.0)
    ap.add_argument("--top-p", type=float, default=0.95)
    ap.add_argument("--max-tokens", type=int, default=32768)
    ap.add_argument("--stream", action="store_true")
    ap.add_argument("--rebuild-packs", action="store_true")
    a = ap.parse_args()
    asyncio.run(async_main(a))


if __name__ == "__main__":
    main()
