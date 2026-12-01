#!/usr/bin/env python3
"""
Research Workspace State, Deterministic Evidence Pre-Check & Safe Git Checkpoint Tool.

Zero external dependencies (Python 3.8+ standard library only).
Provides:
- `init`           : Non-destructive bootstrap of RESEARCH_STATE.md, research/*.md, and .gitignore
- `phase-start`    : Initialize a resumable multi-phase run in research/state.json
- `phase-set`      : Update execution status (pending|running|done|failed|skipped)
- `phase-accept`   : Record cross-model or deterministic acceptance (ONLY path to `accepted`)
- `phase-resume`   : Resolve forward to first non-terminal phase (done-unaccepted is re-audited)
- `phase-status`   : Show clean run progress summary
- `check-evidence` : Zero-LLM deterministic verification that claimed numbers exist in raw files
- `checkpoint`     : Size- and binary-guarded Git staging and commit helper
"""

import argparse
import datetime as dt
import fcntl
import glob
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


TERMINAL_STATUSES = {"accepted", "skipped"}
EXEC_STATUSES = ("pending", "running", "done", "failed", "skipped")
SAME_FAMILY_TOKENS = ("gemini", "antigravity", "self")

BLOCKED_BINARY_EXTS = {
    ".pt", ".pth", ".ckpt", ".safetensors", ".bin", ".onnx",
    ".h5", ".hdf5", ".npz", ".npy", ".parquet", ".arrow",
    ".tar", ".gz", ".tgz", ".bz2", ".xz", ".zip", ".7z", ".rar",
    ".mp4", ".avi", ".mov", ".mkv", ".wav", ".flac", ".pkl", ".joblib",
}

GITIGNORE_ENTRIES = [
    "# --- codex-research workspace hygiene ---",
    "outputs/",
    "scratch/",
    "wandb/",
    "__pycache__/",
    "*.pyc",
    ".pytest_cache/",
    "research/state.lock",
    "*.pt",
    "*.pth",
    "*.ckpt",
    "*.safetensors",
    "*.onnx",
    "*.h5",
    "*.hdf5",
    "*.tar.gz",
    "*.zip",
]


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today_str() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")


def state_path(root: Path) -> Path:
    return root / "research" / "state.json"


def _load_json_unlocked(path: Path) -> Dict[str, Any]:
    if not path.is_file():
        return {"version": 1, "active_run": None, "runs": {}}
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    data.setdefault("version", 1)
    data.setdefault("active_run", None)
    data.setdefault("runs", {})
    return data


def mutate_state(root: Path, mutator) -> Dict[str, Any]:
    path = state_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_suffix(".lock")
    with lock_path.open("a+", encoding="utf-8") as lock_f:
        fcntl.flock(lock_f.fileno(), fcntl.LOCK_EX)
        try:
            data = _load_json_unlocked(path)
            mutator(data)
            fd, tmp_name = tempfile.mkstemp(prefix=".research_state_", dir=str(path.parent))
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                os.replace(tmp_name, path)
            except Exception:
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass
                raise
            return data
        finally:
            fcntl.flock(lock_f.fileno(), fcntl.LOCK_UN)


def write_if_missing(path: Path, content: str, force: bool = False) -> str:
    if path.exists() and not force:
        return "exists"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "created"


def ensure_gitignore(root: Path) -> int:
    gi = root / ".gitignore"
    existing = gi.read_text(encoding="utf-8").splitlines() if gi.is_file() else []
    existing_set = {line.strip() for line in existing}
    to_add = [e for e in GITIGNORE_ENTRIES if e.strip() not in existing_set]
    if not to_add:
        return 0
    prefix = "\n" if existing and existing[-1].strip() != "" else ""
    with gi.open("a", encoding="utf-8") as f:
        f.write(prefix + "\n".join(to_add) + "\n")
    return len(to_add)


def cmd_init(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    title = args.title or root.name
    problem = args.problem or "(TBD — freeze Problem Anchor before coding)"
    now = utc_now_iso()

    for sub in ("research", "scripts", "scratch", "outputs"):
        (root / sub).mkdir(parents=True, exist_ok=True)

    templates: Dict[Path, str] = {
        root / "RESEARCH_STATE.md": f"""# Research State — {title}

**Updated**: {now} | **Git HEAD**: `(run git rev-parse --short HEAD)` | **Active Run**: `(none)`

## Problem Anchor (Immutable)
- **Bottom-line problem**: {problem}
- **Must-solve bottleneck**: (TBD)
- **Non-goals**: (TBD)
- **Constraints**: (TBD)
- **Success condition**: (TBD)

## Current Status & Phase Gate
- **Current Phase**: `init` (`pending`)
- **Active Background Jobs / Codex Threads**:
  - (none)

## Headline Verified Results (Raw-File Backed)
| Run ID | Stage | Variant | Split / Protocol | Primary Metric | Delta vs Base | Raw Evidence |
|--------|-------|---------|------------------|----------------|---------------|--------------|
| — | — | — | — | — | — | — |

## Active Decisions & Constraints (Do Not Repeat)
- (none yet)

## Next Concrete Action
1. Freeze Problem Anchor and scan local repo / literature.
""",
        root / "research" / "LITERATURE.md": f"""# Literature Landscape — {title}

**Updated**: {today_str()}

## Verified Prior Work
| Paper | Year | Venue | arXiv / DOI | Core Mechanism | Key Limitation / Relevance |
|-------|------|-------|-------------|----------------|----------------------------|

## Field Gaps
- **G1**: (TBD)
""",
        root / "research" / "IDEAS.md": f"""# Candidate Ideas & Novelty Log — {title}

**Updated**: {today_str()}

## Active Candidates
| ID | Target Gap | Core Mechanism | Falsification Test | Novelty Verdict | Status |
|----|------------|----------------|--------------------|-----------------|--------|

## Abandoned / Anti-Repeat Memory
- (Record disproved ideas or exact named prior-work overlaps here so future agents never repeat them.)
""",
        root / "research" / "PROPOSAL.md": f"""# Method Proposal — {title}

**Updated**: {today_str()}

## Problem Anchor (Verbatim)
- **Bottom-line problem**: {problem}
- **Must-solve bottleneck**: (TBD)
- **Non-goals**: (TBD)
- **Constraints**: (TBD)
- **Success condition**: (TBD)

## Method Thesis
(One sentence stating the core mechanism claim.)

## Complexity Budget
- **Reused / Frozen**:
- **Newly Added**:
- **Intentionally Excluded**:

## Concrete Design (Modules, Representations, Loss, Inference)
(TBD)

## Minimal Claim-Driven Validation
(TBD)
""",
        root / "research" / "ASSUMPTIONS.md": f"""# Assumption Ledger — {title}

Record every under-determined `interface` or `semantic` decision **before** writing code that depends on it.

| ID | Under-determined Question | Chosen Default | Class | Source | Override Site |
|----|---------------------------|----------------|-------|--------|---------------|

## Notes
- (Explain contested `semantic` choices and one-line overrides here.)
""",
        root / "research" / "EXPERIMENT_PLAN.md": f"""# Experiment Plan — {title}

**Updated**: {today_str()}

## Claim Map
| Claim ID | Claim Statement | Anti-Claim to Rule Out | Minimum Convincing Evidence | Linked Blocks |
|----------|-----------------|------------------------|-----------------------------|---------------|

## Experiment Blocks
(Specify Claim, Split/Protocol, Compared Systems, Decisive Metrics, Seeds, Success Criterion, Failure Interpretation, Priority.)

## Milestone Run Order
| Milestone | Goal | Runs | Decision Gate |
|-----------|------|------|---------------|
| M0 | Sanity (pipeline + metric + overfit/smoke) | R001 | Clean exit + valid JSON output |
| M1 | Strongest Baseline | R002 | Reproduced under locked protocol |
| M2 | Main Method | R003 | Beats M1 on anchor metric |
| M3 | Decisive Ablations & Multi-Seed | R004+ | Isolates mechanism contribution |
""",
        root / "research" / "EXPERIMENT_INDEX.md": f"""# Experiment Index — {title}

Separate execution (`SMOKE`/`MID`/`DEV`/`FINAL`) from conclusion. Keep unknowns as `PENDING` (never `0`). Link every number to its raw output file.

| Run ID | Stage | Variant | Parent Ckpt | Split / Protocol | Primary Metrics (with Units) | Cost / Latency | Status | Raw Evidence Path | Audit / Verdict |
|--------|-------|---------|-------------|------------------|------------------------------|----------------|--------|-------------------|-----------------|
""",
        root / "research" / "FINDINGS.md": f"""# Findings, Negative Results & Decisions — {title}

Record verified insights, negative results, postmortems, and scientific pivots chronologically. Do NOT log transient operational hiccups as scientific facts.

## {today_str()}
- Workspace initialized.
""",
        root / "research" / "REVIEWS.md": f"""# Cross-Model Reviews & Integrity Audits — {title}

Cumulative trail of independent Astra reviews, Experiment Integrity Audits (A-F), Silent-Assumption Sweeps, and Result-to-Claim rulings.
""",
    }

    report: Dict[str, Any] = {"root": str(root), "files": {}}
    for p, content in templates.items():
        report["files"][str(p.relative_to(root))] = write_if_missing(p, content, force=args.force)

    if not state_path(root).exists() or args.force:
        mutate_state(root, lambda d: d.setdefault("initialized_at", now))
        report["files"]["research/state.json"] = "created"
    else:
        report["files"]["research/state.json"] = "exists"

    report["gitignore_lines_added"] = ensure_gitignore(root)

    if args.git_init and not (root / ".git").exists():
        r = subprocess.run(["git", "init"], cwd=str(root), capture_output=True, text=True)
        report["git_init"] = "ok" if r.returncode == 0 else f"failed: {r.stderr.strip()}"

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


def cmd_phase_start(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    phases = [p.strip() for p in args.phases.split(",") if p.strip()]
    if not phases:
        raise ValueError("Provide a non-empty comma-separated --phases list.")
    now = utc_now_iso()

    def _mutate(data: Dict[str, Any]) -> None:
        if args.run_id in data["runs"] and not args.overwrite:
            raise ValueError(f"Run `{args.run_id}` already exists. Pass --overwrite to reset.")
        data["active_run"] = args.run_id
        data["runs"][args.run_id] = {
            "run_id": args.run_id,
            "executor": args.executor,
            "created_at": now,
            "updated_at": now,
            "phase_order": phases,
            "phases": {
                ph: {
                    "status": "pending",
                    "artifact": None,
                    "note": None,
                    "acceptance": None,
                    "updated_at": now,
                }
                for ph in phases
            },
        }

    data = mutate_state(root, _mutate)
    print(json.dumps(data["runs"][args.run_id], indent=2, ensure_ascii=False))
    return 0


def _resolve_run_id(data: Dict[str, Any], requested: Optional[str]) -> str:
    rid = requested or data.get("active_run")
    if not rid or rid not in data.get("runs", {}):
        raise ValueError(f"Run not found: {rid!r}. Available: {list(data.get('runs', {}).keys())}")
    return rid


def cmd_phase_set(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    now = utc_now_iso()

    def _mutate(data: Dict[str, Any]) -> None:
        rid = _resolve_run_id(data, args.run_id)
        run = data["runs"][rid]
        if args.phase not in run["phases"]:
            raise ValueError(f"Unknown phase `{args.phase}`. Valid: {run['phase_order']}")
        ph = run["phases"][args.phase]
        ph["status"] = args.status
        if args.artifact is not None:
            ph["artifact"] = args.artifact
        if args.note is not None:
            ph["note"] = args.note
        if args.status in ("pending", "running", "failed"):
            ph["acceptance"] = None
        ph["updated_at"] = now
        run["updated_at"] = now

    data = mutate_state(root, _mutate)
    rid = _resolve_run_id(data, args.run_id)
    print(json.dumps(data["runs"][rid]["phases"][args.phase], indent=2, ensure_ascii=False))
    return 0


def cmd_phase_accept(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    now = utc_now_iso()
    reviewer_lower = args.reviewer.strip().lower()

    if not args.verdict_id.strip():
        raise ValueError("--verdict-id must be a non-empty durable handle (thread_id, trace path, or verifier name).")
    if not args.reviewer.strip():
        raise ValueError("--reviewer must name the cross-model reviewer or deterministic verifier.")

    # Guard against accidental same-family self-acquittal unless deterministic verifier
    if not reviewer_lower.startswith("deterministic:"):
        for tok in SAME_FAMILY_TOKENS:
            if tok in reviewer_lower:
                raise ValueError(
                    f"Refusing self-acquittal: reviewer `{args.reviewer}` looks same-family as executor. "
                    "Use a cross-model reviewer (e.g. `gpt-6.2-astra`) or `deterministic:<tool>`."
                )

    def _mutate(data: Dict[str, Any]) -> None:
        rid = _resolve_run_id(data, args.run_id)
        run = data["runs"][rid]
        if args.phase not in run["phases"]:
            raise ValueError(f"Unknown phase `{args.phase}`. Valid: {run['phase_order']}")
        ph = run["phases"][args.phase]
        if ph["status"] != "done" and not args.force:
            raise ValueError(
                f"Phase `{args.phase}` is `{ph['status']}` (must be `done` before accepting, "
                "or pass --force for deterministic-only gates)."
            )
        ph["status"] = "accepted"
        ph["acceptance"] = {
            "verdict_id": args.verdict_id.strip(),
            "reviewer": args.reviewer.strip(),
            "verdict": args.verdict,
            "score": args.score,
            "accepted_at": now,
        }
        ph["updated_at"] = now
        run["updated_at"] = now

    data = mutate_state(root, _mutate)
    rid = _resolve_run_id(data, args.run_id)
    print(json.dumps(data["runs"][rid]["phases"][args.phase], indent=2, ensure_ascii=False))
    return 0


def cmd_phase_resume(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    data = _load_json_unlocked(state_path(root))
    rid = _resolve_run_id(data, args.run_id)
    run = data["runs"][rid]
    next_phase = None
    next_status = None
    for ph in run["phase_order"]:
        st = run["phases"][ph]["status"]
        if st not in TERMINAL_STATUSES:
            next_phase = ph
            next_status = st
            break
    out = {
        "run_id": rid,
        "resume_phase": next_phase,
        "current_status": next_status,
        "all_terminal": next_phase is None,
    }
    if args.plain:
        print(next_phase or "COMPLETE")
    else:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


def cmd_phase_status(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    data = _load_json_unlocked(state_path(root))
    if not data.get("runs"):
        print("No resumable runs recorded in research/state.json yet.")
        return 0
    rid = _resolve_run_id(data, args.run_id)
    run = data["runs"][rid]
    if args.json_output:
        print(json.dumps(run, indent=2, ensure_ascii=False))
        return 0
    print(f"Run: {rid} (executor={run.get('executor')}, updated={run.get('updated_at')})")
    for ph in run["phase_order"]:
        info = run["phases"][ph]
        acc = info.get("acceptance")
        acc_str = ""
        if acc:
            acc_str = f" | reviewer={acc.get('reviewer')} id={acc.get('verdict_id')}"
            if acc.get("verdict"):
                acc_str += f" verdict={acc.get('verdict')}"
        art_str = f" | artifact={info['artifact']}" if info.get("artifact") else ""
        print(f"  - {ph:14s} : {info['status']:10s}{art_str}{acc_str}")
    return 0


# --- Deterministic Evidence Pre-Check ---

NUM_RE = re.compile(r"(?<![A-Za-z0-9_])[-+]?(?:\d+\.\d+|\d+)(?:[eE][-+]?\d+)?%?")


def _extract_json_values(obj: Any, out_nums: List[float], out_strs: List[str]) -> None:
    if isinstance(obj, bool):
        out_strs.append(str(obj).lower())
    elif isinstance(obj, (int, float)):
        out_nums.append(float(obj))
        out_strs.append(str(obj))
    elif isinstance(obj, str):
        out_strs.append(obj)
    elif isinstance(obj, list):
        for item in obj:
            _extract_json_values(item, out_nums, out_strs)
    elif isinstance(obj, dict):
        for v in obj.values():
            _extract_json_values(v, out_nums, out_strs)


def _parse_numeric_claim(val: Any) -> Tuple[Optional[float], bool]:
    if isinstance(val, bool):
        return None, False
    if isinstance(val, (int, float)):
        return float(val), False
    s = str(val).strip()
    is_pct = s.endswith("%")
    if is_pct:
        s = s[:-1].strip()
    try:
        return float(s), is_pct
    except ValueError:
        return None, False


def _num_matches(target: float, is_pct: bool, candidate: float, cand_is_pct: bool) -> bool:
    pairs = [(target, candidate)]
    if is_pct and not cand_is_pct:
        pairs.append((target / 100.0, candidate))
    elif not is_pct and cand_is_pct:
        pairs.append((target * 100.0, candidate))
    for a, b in pairs:
        if math.isclose(a, b, rel_tol=1e-4, abs_tol=1e-4):
            return True
    return False


def _verify_in_file(path: Path, claim_val: Any) -> Tuple[bool, str]:
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    target_num, target_pct = _parse_numeric_claim(claim_val)

    # 1. Try JSON structured extraction first
    if path.suffix.lower() == ".json":
        try:
            obj = json.loads(raw_text)
            nums: List[float] = []
            strs: List[str] = []
            _extract_json_values(obj, nums, strs)
            if target_num is not None:
                for n in nums:
                    if _num_matches(target_num, target_pct, n, False):
                        return True, f"json numeric match ({n})"
            claim_str = str(claim_val).strip()
            for s in strs:
                if claim_str and claim_str in s:
                    return True, "json string match"
        except json.JSONDecodeError:
            pass

    # 2. Numeric token scan in raw text (avoids substring false positives like '7' in '172')
    if target_num is not None:
        for m in NUM_RE.finditer(raw_text):
            tok = m.group(0)
            c_pct = tok.endswith("%")
            try:
                c_num = float(tok[:-1] if c_pct else tok)
            except ValueError:
                continue
            if _num_matches(target_num, target_pct, c_num, c_pct):
                return True, f"numeric token match ({tok})"
        return False, "numeric value not found in file"

    # 3. Non-numeric exact string match
    claim_str = str(claim_val).strip()
    if claim_str and claim_str in raw_text:
        return True, "exact string match"
    return False, "string value not found in file"


def cmd_check_evidence(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    claims_path = Path(args.claims).expanduser()
    if not claims_path.is_absolute():
        claims_path = (root / claims_path).resolve()
    claims = json.loads(claims_path.read_text(encoding="utf-8"))
    if not isinstance(claims, list):
        raise ValueError("Claims JSON must be a list of {id, value, source} objects.")

    results: List[Dict[str, Any]] = []
    summary: Dict[str, int] = {"verified": 0, "value_not_found": 0, "path_missing": 0, "unparseable": 0}

    for idx, item in enumerate(claims):
        if not isinstance(item, dict) or "source" not in item or "value" not in item:
            results.append({"id": f"item_{idx}", "status": "unparseable", "detail": "missing value or source"})
            summary["unparseable"] += 1
            continue

        cid = str(item.get("id", f"claim_{idx}"))
        val = item["value"]
        src = str(item["source"])
        src_pattern = str(Path(src).expanduser()) if Path(src).is_absolute() else str(root / src)
        matched_paths = sorted(Path(p) for p in glob.glob(src_pattern, recursive=True) if Path(p).is_file())

        if not matched_paths:
            results.append({"id": cid, "value": val, "source": src, "status": "path_missing"})
            summary["path_missing"] += 1
            continue

        found = False
        detail = ""
        matched_file = None
        for mp in matched_paths:
            ok, msg = _verify_in_file(mp, val)
            if ok:
                found = True
                detail = msg
                matched_file = str(mp.relative_to(root)) if str(mp).startswith(str(root)) else str(mp)
                break
            detail = msg

        status = "verified" if found else "value_not_found"
        summary[status] += 1
        rec: Dict[str, Any] = {"id": cid, "value": val, "source": src, "status": status, "detail": detail}
        if matched_file:
            rec["matched_file"] = matched_file
        results.append(rec)

    payload = {"results": results, "summary": summary}
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if summary["value_not_found"] == 0 and summary["path_missing"] == 0 else 1


# --- Safe Git Checkpoint ---

def _git(root: Path, *git_args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *git_args],
        cwd=str(root),
        capture_output=True,
        text=True,
    )


def cmd_checkpoint(args: argparse.Namespace) -> int:
    root = Path(args.root).expanduser().resolve()
    check = _git(root, "rev-parse", "--show-toplevel")
    if check.returncode != 0:
        print(f"ERROR: {root} is not inside a Git repository.", file=sys.stderr)
        return 1
    repo_root = Path(check.stdout.strip()).resolve()

    status_cmd = ["status", "--porcelain=v1", "-uall"]
    if args.paths:
        status_cmd.append("--")
        status_cmd.extend(args.paths)
    st = _git(repo_root, *status_cmd)
    if st.returncode != 0:
        print(f"ERROR: git status failed: {st.stderr.strip()}", file=sys.stderr)
        return 1

    candidates: List[str] = []
    for line in st.stdout.splitlines():
        if not line.strip():
            continue
        raw_path = line[3:].strip()
        if " -> " in raw_path:
            raw_path = raw_path.split(" -> ", 1)[1].strip()
        if raw_path.startswith('"') and raw_path.endswith('"'):
            raw_path = raw_path[1:-1]
        candidates.append(raw_path)

    if not candidates:
        print(json.dumps({"status": "clean", "message": "Nothing to checkpoint."}, indent=2))
        return 0

    max_bytes = int(args.max_mb * 1024 * 1024)
    blocked: List[Dict[str, Any]] = []
    safe_files: List[str] = []

    for rel in candidates:
        fp = repo_root / rel
        if not fp.exists():
            # Deleted file — safe to stage deletion
            safe_files.append(rel)
            continue
        if fp.is_dir():
            continue
        size = fp.stat().st_size
        ext = fp.suffix.lower()
        reasons: List[str] = []
        if not args.allow_large and size > max_bytes:
            reasons.append(f"size {size / (1024 * 1024):.2f}MB > {args.max_mb}MB")
        if not args.allow_large and ext in BLOCKED_BINARY_EXTS:
            reasons.append(f"blocked binary/weight extension `{ext}`")
        if reasons:
            blocked.append({"path": rel, "reasons": reasons})
        else:
            safe_files.append(rel)

    if blocked:
        print(
            json.dumps(
                {
                    "status": "blocked",
                    "reason": "Refusing to commit large or binary/weight files. Add them to .gitignore or exclude via --paths.",
                    "blocked_files": blocked,
                    "safe_files": safe_files,
                },
                indent=2,
                ensure_ascii=False,
            ),
            file=sys.stderr,
        )
        return 2

    if args.dry_run:
        print(
            json.dumps(
                {"status": "dry_run", "commit_message": args.message, "files_to_commit": safe_files},
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    add = _git(repo_root, "add", "--", *safe_files)
    if add.returncode != 0:
        print(f"ERROR: git add failed: {add.stderr.strip()}", file=sys.stderr)
        return 1

    commit = _git(repo_root, "commit", "-m", args.message)
    if commit.returncode != 0:
        print(f"ERROR: git commit failed: {commit.stderr.strip() or commit.stdout.strip()}", file=sys.stderr)
        return 1

    sha = _git(repo_root, "rev-parse", "--short", "HEAD").stdout.strip()
    print(
        json.dumps(
            {
                "status": "committed",
                "sha": sha,
                "message": args.message,
                "files_committed": safe_files,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="research_state.py",
        description="Resumable research state, deterministic evidence pre-check, and safe Git checkpoints",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Non-destructively initialize RESEARCH_STATE.md, research/*.md, and .gitignore")
    p_init.add_argument("root", help="Project root directory")
    p_init.add_argument("--title", help="Project title")
    p_init.add_argument("--problem", help="Initial bottom-line problem statement")
    p_init.add_argument("--git-init", action="store_true", help="Run `git init` if not already a git repo")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing scaffold files")
    p_init.set_defaults(func=cmd_init)

    p_ps = sub.add_parser("phase-start", help="Start a resumable multi-phase run")
    p_ps.add_argument("root")
    p_ps.add_argument("run_id")
    p_ps.add_argument("--phases", required=True, help="Comma-separated ordered phases")
    p_ps.add_argument("--executor", default="antigravity-gemini")
    p_ps.add_argument("--overwrite", action="store_true")
    p_ps.set_defaults(func=cmd_phase_start)

    p_set = sub.add_parser("phase-set", help="Set execution status of a phase (never `accepted`)")
    p_set.add_argument("root")
    p_set.add_argument("run_id")
    p_set.add_argument("phase")
    p_set.add_argument("status", choices=EXEC_STATUSES)
    p_set.add_argument("--artifact")
    p_set.add_argument("--note")
    p_set.set_defaults(func=cmd_phase_set)

    p_acc = sub.add_parser("phase-accept", help="Mark a `done` phase `accepted` with a cross-model or deterministic receipt")
    p_acc.add_argument("root")
    p_acc.add_argument("run_id")
    p_acc.add_argument("phase")
    p_acc.add_argument("--verdict-id", required=True, help="Durable thread_id, trace path, or verifier receipt")
    p_acc.add_argument("--reviewer", required=True, help="Cross-model reviewer (e.g. gpt-6.2-astra) or deterministic:<tool>")
    p_acc.add_argument("--verdict", default="PASS")
    p_acc.add_argument("--score", type=float)
    p_acc.add_argument("--force", action="store_true", help="Allow accepting without prior `done` (deterministic-only phase)")
    p_acc.set_defaults(func=cmd_phase_accept)

    p_res = sub.add_parser("phase-resume", help="Resolve forward to first non-terminal phase")
    p_res.add_argument("root")
    p_res.add_argument("run_id", nargs="?")
    p_res.add_argument("--plain", action="store_true")
    p_res.set_defaults(func=cmd_phase_resume)

    p_st = sub.add_parser("phase-status", help="Show status of all phases in the run")
    p_st.add_argument("root")
    p_st.add_argument("run_id", nargs="?")
    p_st.add_argument("--json-output", action="store_true")
    p_st.set_defaults(func=cmd_phase_status)

    p_ev = sub.add_parser("check-evidence", help="Deterministically verify claimed numbers against raw result files")
    p_ev.add_argument("root")
    p_ev.add_argument("--claims", required=True, help="Path to claims JSON list")
    p_ev.set_defaults(func=cmd_check_evidence)

    p_cp = sub.add_parser("checkpoint", help="Size- and binary-guarded Git commit checkpoint")
    p_cp.add_argument("root")
    p_cp.add_argument("-m", "--message", required=True, help="Git commit message")
    p_cp.add_argument("--paths", nargs="*", help="Optional scoped file/dir paths to stage")
    p_cp.add_argument("--max-mb", type=float, default=5.0, help="Max file size allowed in MB (default 5.0)")
    p_cp.add_argument("--allow-large", action="store_true", help="Bypass size and binary extension guard")
    p_cp.add_argument("--dry-run", action="store_true", help="Show files that would be committed without committing")
    p_cp.set_defaults(func=cmd_checkpoint)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
