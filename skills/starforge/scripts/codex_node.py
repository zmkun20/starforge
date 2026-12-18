#!/usr/bin/env python3
"""
Antigravity x Codex Research Bridge (codex_node.py).

Zero external dependencies (Python 3.8+ standard library only).
Provides:
- Role-based routing: think (gpt-6.3-astra xhigh), code (gpt-6.3-astra high), exec (gpt-6.1-terra)
- Difficulty-adaptive reasoning effort (default ceiling `xhigh`)
- Full local permissions by default for execution, read-only for independent `audit`
- Disk-first `--context-file` / `--file` handoff so Codex reads real local files
- Concurrent-safe stateful session registry with human-friendly aliases
- Live stderr progress stream and structured stdout summaries
"""

import argparse
import datetime as dt
import fcntl
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


ROLE_DEFAULTS: Dict[str, Dict[str, str]] = {
    "think": {
        "model": os.environ.get("CODEX_COLLAB_MODEL_THINK", "gpt-6.3-astra"),
        "effort": os.environ.get("CODEX_COLLAB_EFFORT_THINK", "xhigh"),
        "service_tier": os.environ.get("CODEX_COLLAB_TIER_THINK", "default"),
        "description": "Deep thinking, 4-expert council reviews, architecture/method refinement, novelty/claim judgment, adversarial review (xhigh, non-fast)",
    },
    "code": {
        "model": os.environ.get("CODEX_COLLAB_MODEL_CODE", "gpt-6.3-astra"),
        "effort": os.environ.get("CODEX_COLLAB_EFFORT_CODE", "high"),
        "service_tier": os.environ.get("CODEX_COLLAB_TIER_CODE", "default"),
        "description": "Idea implementation (spine + rungs), refactoring, complex debugging, review fixes (gpt-6.3-astra high, standard non-fast; mandatory Neon High independent diff review with anti-defensive-code check)",
    },
    "exec": {
        "model": os.environ.get("CODEX_COLLAB_MODEL_EXEC", "gpt-6.1-terra"),
        "effort": os.environ.get("CODEX_COLLAB_EFFORT_EXEC", "medium"),
        "service_tier": os.environ.get("CODEX_COLLAB_TIER_EXEC", "priority"),
        "description": "Supervised experiments, batch queues, GPU/log health checks, verification (Fast priority)",
    },
}

VALID_EFFORTS = ("low", "medium", "high", "xhigh", "max", "ultra")
VALID_SANDBOXES = ("full", "workspace-write", "read-only")
VALID_SERVICE_TIERS = ("default", "priority", "flex")


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def find_codex_bin() -> str:
    env_bin = os.environ.get("CODEX_BIN")
    if env_bin and os.path.isfile(env_bin) and os.access(env_bin, os.X_OK):
        return env_bin
    found = shutil.which("codex")
    if found:
        return found
    for candidate in (
        Path.home() / ".local" / "bin" / "codex",
        Path("/usr/local/bin/codex"),
    ):
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    raise FileNotFoundError(
        "Could not locate `codex` binary. Install Codex CLI or set CODEX_BIN."
    )


def state_file_path() -> Path:
    custom = os.environ.get("CODEX_COLLAB_STATE_FILE")
    if custom:
        return Path(custom).expanduser()
    codex_home = Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))).expanduser()
    return codex_home / "codex_collab_sessions.json"


def _load_state_unlocked(path: Path) -> Dict[str, Any]:
    if not path.is_file():
        return {"sessions": [], "aliases": {}}
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return {"sessions": [], "aliases": {}}
        data.setdefault("sessions", [])
        data.setdefault("aliases", {})
        return data
    except Exception:
        return {"sessions": [], "aliases": {}}


def load_state() -> Dict[str, Any]:
    return _load_state_unlocked(state_file_path())


def update_state_locked(mutator) -> Dict[str, Any]:
    path = state_file_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_suffix(".lock")
    with lock_path.open("a+", encoding="utf-8") as lock_f:
        fcntl.flock(lock_f.fileno(), fcntl.LOCK_EX)
        try:
            state = _load_state_unlocked(path)
            mutator(state)
            state["sessions"] = state.get("sessions", [])[-200:]
            fd, tmp_name = tempfile.mkstemp(prefix=".codex_collab_", dir=str(path.parent))
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    json.dump(state, f, indent=2, ensure_ascii=False)
                os.replace(tmp_name, path)
            except Exception:
                try:
                    os.unlink(tmp_name)
                except OSError:
                    pass
                raise
            return state
        finally:
            fcntl.flock(lock_f.fileno(), fcntl.LOCK_UN)


def resolve_session(ref: str) -> Tuple[str, Optional[Dict[str, Any]]]:
    """Resolve alias, 'last', or raw thread_id into (target, metadata)."""
    state = load_state()
    sessions: List[Dict[str, Any]] = state.get("sessions", [])
    aliases: Dict[str, str] = state.get("aliases", {})

    if ref == "last":
        if sessions:
            latest = sessions[-1]
            return latest["thread_id"], latest
        return "--last", None

    if ref in aliases:
        tid = aliases[ref]
        for entry in reversed(sessions):
            if entry.get("thread_id") == tid:
                return tid, entry
        return tid, None

    for entry in reversed(sessions):
        if entry.get("thread_id") == ref:
            return ref, entry

    return ref, None


def record_session(
    thread_id: str,
    alias: Optional[str],
    role: str,
    model: str,
    effort: str,
    cwd: str,
    prompt_preview: str,
    action: str,
    service_tier: str = "default",
) -> None:
    if not thread_id:
        return

    now = utc_now_iso()
    clean_preview = " ".join(prompt_preview.strip().split())[:140]

    def _mutate(state: Dict[str, Any]) -> None:
        sessions: List[Dict[str, Any]] = state.get("sessions", [])
        aliases: Dict[str, str] = state.get("aliases", {})

        existing_alias = alias
        if not existing_alias:
            for k, v in aliases.items():
                if v == thread_id:
                    existing_alias = k
                    break
        if alias:
            aliases[alias] = thread_id

        updated = False
        for entry in sessions:
            if entry.get("thread_id") == thread_id:
                entry["alias"] = existing_alias or entry.get("alias")
                entry["role"] = role
                entry["model"] = model
                entry["effort"] = effort
                entry["service_tier"] = service_tier
                entry["cwd"] = cwd
                entry["updated_at"] = now
                entry["turns"] = int(entry.get("turns", 1)) + 1
                entry["last_action"] = action
                if clean_preview:
                    entry["last_prompt"] = clean_preview
                updated = True
                break

        if not updated:
            sessions.append(
                {
                    "thread_id": thread_id,
                    "alias": existing_alias,
                    "role": role,
                    "model": model,
                    "effort": effort,
                    "service_tier": service_tier,
                    "cwd": cwd,
                    "created_at": now,
                    "updated_at": now,
                    "turns": 1,
                    "last_action": action,
                    "last_prompt": clean_preview,
                }
            )

        state["sessions"] = sessions
        state["aliases"] = aliases

    update_state_locked(_mutate)


def read_prompt(prompt_arg: Optional[str], prompt_file: Optional[str], required: bool = True) -> str:
    if prompt_file:
        text = Path(prompt_file).read_text(encoding="utf-8")
        if text.strip():
            return text
        raise ValueError(f"Prompt file is empty: {prompt_file}")

    if prompt_arg is not None and prompt_arg != "-":
        return prompt_arg

    if not sys.stdin.isatty():
        text = sys.stdin.read()
        if text.strip():
            return text

    if required:
        raise ValueError("No prompt provided. Use --prompt, --prompt-file, or pipe via stdin.")
    return ""


def prepend_file_references(
    prompt_text: str,
    files: List[str],
    cwd: str,
    header: str,
    strict_exists: bool = False,
) -> str:
    if not files:
        return prompt_text
    base = Path(cwd)
    lines = [header]
    missing: List[str] = []
    for raw in files:
        p = Path(raw).expanduser()
        if not p.is_absolute():
            p = (base / p).resolve()
        else:
            p = p.resolve()
        exists = p.exists()
        tag = "" if exists else " [MISSING ON DISK]"
        if not exists:
            missing.append(str(p))
        lines.append(f"- {p}{tag}")
    if strict_exists and missing:
        raise FileNotFoundError(f"Context file(s) not found: {', '.join(missing)}")
    lines.append("")
    return "\n".join(lines) + "\n" + prompt_text


def resolve_model_and_effort(
    role: Optional[str],
    model_override: Optional[str],
    effort_override: Optional[str],
    fallback_role: str = "code",
    prev_meta: Optional[Dict[str, Any]] = None,
    default_effort_override: Optional[str] = None,
    service_tier_override: Optional[str] = None,
) -> Tuple[str, str, str, str]:
    effective_role = role or (prev_meta.get("role") if prev_meta else None) or fallback_role
    preset = ROLE_DEFAULTS.get(effective_role, ROLE_DEFAULTS["code"])

    if model_override:
        model = model_override
    elif role:
        model = preset["model"]
    elif prev_meta and prev_meta.get("model"):
        model = prev_meta["model"]
    else:
        model = preset["model"]

    if effort_override:
        effort = effort_override
    elif default_effort_override:
        effort = default_effort_override
    elif role:
        effort = preset["effort"]
    elif prev_meta and prev_meta.get("effort"):
        effort = prev_meta["effort"]
    else:
        effort = preset["effort"]

    if service_tier_override:
        service_tier = service_tier_override
    elif role:
        service_tier = preset["service_tier"]
    elif prev_meta and prev_meta.get("service_tier"):
        service_tier = prev_meta["service_tier"]
    else:
        service_tier = preset["service_tier"]

    return effective_role, model, effort, service_tier


def log_progress(msg: str, enabled: bool) -> None:
    if enabled:
        ts = dt.datetime.now().strftime("%H:%M:%S")
        sys.stderr.write(f"[codex-node {ts}] {msg}\n")
        sys.stderr.flush()


def run_codex_jsonl(
    cmd: List[str],
    cwd: str,
    prompt_text: Optional[str],
    stream_progress: bool,
) -> Dict[str, Any]:
    env = os.environ.copy()
    env.setdefault("TERM", "xterm-256color")

    log_progress(f"Launching: {' '.join(cmd)} (cwd={cwd})", stream_progress)

    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        stdin=subprocess.PIPE if prompt_text is not None else subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
        env=env,
    )

    if prompt_text is not None and proc.stdin is not None:
        try:
            proc.stdin.write(prompt_text)
            proc.stdin.close()
        except BrokenPipeError:
            pass

    thread_id = ""
    agent_messages: List[str] = []
    commands_run: List[Dict[str, Any]] = []
    files_changed: List[str] = []
    warnings: List[str] = []
    errors: List[str] = []
    usage: Dict[str, Any] = {}
    raw_non_json: List[str] = []

    assert proc.stdout is not None
    for raw_line in proc.stdout:
        line = raw_line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            raw_non_json.append(line)
            continue

        etype = ev.get("type", "")
        if etype == "thread.started":
            thread_id = ev.get("thread_id", "") or thread_id
            log_progress(f"Thread started: {thread_id}", stream_progress)

        elif etype == "turn.started":
            log_progress("Turn started...", stream_progress)

        elif etype == "item.started":
            item = ev.get("item") or {}
            itype = item.get("type", "")
            if itype == "command_execution":
                cstr = item.get("command", "")
                log_progress(f"Running command: {cstr[:120]}", stream_progress)

        elif etype == "item.completed":
            item = ev.get("item") or {}
            itype = item.get("type", "")
            if itype == "agent_message":
                txt = item.get("text", "")
                if txt:
                    agent_messages.append(txt)
                    preview = " ".join(txt.split())[:100]
                    log_progress(f"Agent message received ({len(txt)} chars): {preview}", stream_progress)
            elif itype == "command_execution":
                cstr = item.get("command", "")
                rc = item.get("exit_code")
                commands_run.append({"command": cstr, "exit_code": rc})
                log_progress(f"Command finished (exit={rc}): {cstr[:100]}", stream_progress)
            elif itype == "file_change":
                changes = item.get("changes") or []
                for ch in changes:
                    p = ch.get("path")
                    kind = ch.get("kind", "")
                    if p:
                        files_changed.append(f"{kind}:{p}" if kind else p)
                        log_progress(f"File change ({kind}): {p}", stream_progress)
            elif itype == "error":
                wmsg = item.get("message") or json.dumps(item, ensure_ascii=False)
                warnings.append(wmsg)
                log_progress(f"Notice/Warning: {wmsg}", stream_progress)

        elif etype == "turn.completed":
            usage = ev.get("usage") or {}
            log_progress(
                f"Turn completed (in={usage.get('input_tokens', 0)}, "
                f"cached={usage.get('cached_input_tokens', 0)}, "
                f"out={usage.get('output_tokens', 0)})",
                stream_progress,
            )

        elif etype in ("error", "turn.failed"):
            emsg = ev.get("message") or (ev.get("error") or {}).get("message") or json.dumps(ev, ensure_ascii=False)
            errors.append(str(emsg))
            log_progress(f"Failure event: {emsg}", stream_progress)

    stderr_text = proc.stderr.read() if proc.stderr is not None else ""
    returncode = proc.wait()

    if returncode != 0 and stderr_text.strip():
        errors.append(stderr_text.strip())

    final_message = agent_messages[-1] if agent_messages else "\n".join(raw_non_json).strip()

    return {
        "ok": returncode == 0 and not errors,
        "exit_code": returncode,
        "thread_id": thread_id,
        "final_message": final_message,
        "all_messages": agent_messages,
        "commands_run": commands_run,
        "files_changed": files_changed,
        "usage": usage,
        "warnings": warnings,
        "errors": errors,
        "stderr": stderr_text.strip(),
    }


def emit_result(
    result: Dict[str, Any],
    role: str,
    model: str,
    effort: str,
    sandbox: str,
    cwd: str,
    alias: Optional[str],
    json_output: bool,
    service_tier: str = "default",
) -> None:
    payload = {
        "ok": result["ok"],
        "exit_code": result["exit_code"],
        "thread_id": result["thread_id"],
        "alias": alias,
        "role": role,
        "model": model,
        "effort": effort,
        "service_tier": service_tier,
        "sandbox": sandbox,
        "cwd": cwd,
        "usage": result["usage"],
        "files_changed": result["files_changed"],
        "commands_count": len(result["commands_run"]),
        "commands_run": result["commands_run"],
        "warnings": result["warnings"],
        "errors": result["errors"],
        "final_message": result["final_message"],
    }

    if json_output:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return

    print("=== CODEX NODE RESULT ===")
    print(f"status   : {'OK' if payload['ok'] else 'FAILED'} (exit={payload['exit_code']})")
    print(f"thread_id: {payload['thread_id'] or '(none)'}")
    if alias:
        print(f"alias    : {alias}")
    print(f"routing  : role={role} | model={model} | effort={effort} | tier={service_tier} | sandbox={sandbox}")
    print(f"cwd      : {cwd}")
    if payload["usage"]:
        u = payload["usage"]
        print(
            f"usage    : input={u.get('input_tokens', 0)} "
            f"(cached={u.get('cached_input_tokens', 0)}), "
            f"output={u.get('output_tokens', 0)}"
        )
    if payload["files_changed"]:
        print(f"files    : {', '.join(payload['files_changed'])}")
    if payload["commands_count"]:
        print(f"commands : {payload['commands_count']} executed")
    if payload["warnings"]:
        print("--- WARNINGS ---")
        for warn in payload["warnings"]:
            print(warn)
    if payload["errors"]:
        print("--- ERRORS ---")
        for err in payload["errors"]:
            print(err)
    print("--- RESPONSE ---")
    print(payload["final_message"] or "(empty response)")


def add_common_exec_flags(
    cmd: List[str],
    model: str,
    effort: str,
    sandbox: str,
    supports_sandbox_flag: bool,
    worktree: bool,
    images: List[str],
    ephemeral: bool,
    output_file: Optional[str],
    service_tier: str = "default",
) -> None:
    cmd.extend(["-m", model])
    cmd.extend(["-c", f'model_reasoning_effort="{effort}"'])
    cmd.extend(["-c", f'service_tier="{service_tier}"'])
    if sandbox == "full":
        cmd.append("--dangerously-bypass-approvals-and-sandbox")
    elif supports_sandbox_flag:
        cmd.extend(["-s", sandbox])
    if worktree:
        cmd.append("--worktree")
    for img in images:
        cmd.extend(["-i", img])
    if ephemeral:
        cmd.append("--ephemeral")
    cmd.append("--skip-git-repo-check")
    cmd.append("--json")
    if output_file:
        cmd.extend(["-o", output_file])


def cmd_doctor(args: argparse.Namespace) -> int:
    try:
        codex_bin = find_codex_bin()
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    ver = subprocess.run([codex_bin, "--version"], capture_output=True, text=True)
    info = {
        "codex_bin": codex_bin,
        "version": ver.stdout.strip() or ver.stderr.strip(),
        "state_file": str(state_file_path()),
        "roles": ROLE_DEFAULTS,
        "valid_efforts": list(VALID_EFFORTS),
        "default_exec_sandbox": "full (--dangerously-bypass-approvals-and-sandbox)",
        "default_audit_sandbox": "read-only (cold independent verification)",
    }
    print(json.dumps(info, indent=2, ensure_ascii=False))
    return 0


def cmd_sessions(args: argparse.Namespace) -> int:
    state = load_state()
    sessions = state.get("sessions", [])
    if args.json_output:
        print(json.dumps(sessions[-args.limit :], indent=2, ensure_ascii=False))
        return 0
    if not sessions:
        print("No tracked codex-research sessions yet.")
        return 0
    for s in reversed(sessions[-args.limit :]):
        alias = f" [{s['alias']}]" if s.get("alias") else ""
        print(
            f"{s.get('updated_at', '')} | {s.get('thread_id')}{alias} | "
            f"{s.get('role')}:{s.get('model')}({s.get('effort')}) | "
            f"turns={s.get('turns', 1)} | cwd={s.get('cwd')}"
        )
        if s.get("last_prompt"):
            print(f"    last: {s['last_prompt']}")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    codex_bin = find_codex_bin()
    cwd = str(Path(args.cwd).expanduser().resolve())
    role, model, effort, service_tier = resolve_model_and_effort(
        args.role, args.model, args.effort, fallback_role="code", service_tier_override=args.service_tier
    )
    prompt_text = read_prompt(args.prompt, args.prompt_file, required=True)
    prompt_text = prepend_file_references(
        prompt_text,
        args.context_file or [],
        cwd=cwd,
        header="=== LOCAL CONTEXT FILES (READ DIRECTLY FROM DISK BEFORE ACTING) ===",
        strict_exists=False,
    )

    cmd = [codex_bin, "exec", "-C", cwd]
    for extra_dir in args.add_dir or []:
        cmd.extend(["--add-dir", str(Path(extra_dir).expanduser().resolve())])
    add_common_exec_flags(
        cmd=cmd,
        model=model,
        effort=effort,
        sandbox=args.sandbox,
        supports_sandbox_flag=True,
        worktree=args.worktree,
        images=args.image or [],
        ephemeral=args.ephemeral,
        output_file=args.output_file,
        service_tier=service_tier,
    )
    cmd.append("-")

    result = run_codex_jsonl(cmd, cwd=cwd, prompt_text=prompt_text, stream_progress=not args.quiet_progress)
    if result["thread_id"] and not args.ephemeral:
        record_session(
            thread_id=result["thread_id"],
            alias=args.name,
            role=role,
            model=model,
            effort=effort,
            cwd=cwd,
            prompt_preview=prompt_text,
            action="run",
            service_tier=service_tier,
        )
    emit_result(result, role, model, effort, args.sandbox, cwd, args.name, args.json_output, service_tier=service_tier)
    return 0 if result["ok"] else (result["exit_code"] or 1)


def cmd_audit(args: argparse.Namespace) -> int:
    """Cold independent read-only audit/review (defaults to Astra xhigh, non-fast, read-only)."""
    codex_bin = find_codex_bin()
    cwd = str(Path(args.cwd).expanduser().resolve())
    role, model, effort, service_tier = resolve_model_and_effort(
        args.role,
        args.model,
        args.effort,
        fallback_role="think",
        default_effort_override="high",
        service_tier_override=args.service_tier,
    )
    prompt_text = read_prompt(args.prompt, args.prompt_file, required=True)
    prompt_text = prepend_file_references(
        prompt_text,
        args.file or [],
        cwd=cwd,
        header=(
            "=== INDEPENDENT COLD AUDIT TARGETS (PATHS ONLY — READ DIRECTLY FROM DISK) ===\n"
            "You are an independent cross-model auditor in read-only mode. Verify claims directly "
            "against raw code and result files; do not trust executor summaries."
        ),
        strict_exists=False,
    )

    cmd = [codex_bin, "exec", "-C", cwd]
    add_common_exec_flags(
        cmd=cmd,
        model=model,
        effort=effort,
        sandbox="read-only",
        supports_sandbox_flag=True,
        worktree=False,
        images=args.image or [],
        ephemeral=args.ephemeral,
        output_file=args.output_file,
        service_tier=service_tier,
    )
    cmd.append("-")

    result = run_codex_jsonl(cmd, cwd=cwd, prompt_text=prompt_text, stream_progress=not args.quiet_progress)
    if result["thread_id"] and not args.ephemeral:
        record_session(
            thread_id=result["thread_id"],
            alias=args.name,
            role=role,
            model=model,
            effort=effort,
            cwd=cwd,
            prompt_preview=prompt_text,
            action="audit",
            service_tier=service_tier,
        )
    emit_result(result, role, model, effort, "read-only", cwd, args.name, args.json_output, service_tier=service_tier)
    return 0 if result["ok"] else (result["exit_code"] or 1)


def cmd_resume(args: argparse.Namespace) -> int:
    codex_bin = find_codex_bin()
    target, prev_meta = resolve_session(args.session)
    cwd_raw = args.cwd or (prev_meta.get("cwd") if prev_meta else None) or os.getcwd()
    cwd = str(Path(cwd_raw).expanduser().resolve())
    role, model, effort, service_tier = resolve_model_and_effort(
        args.role,
        args.model,
        args.effort,
        fallback_role="code",
        prev_meta=prev_meta,
        service_tier_override=args.service_tier,
    )
    prompt_text = read_prompt(args.prompt, args.prompt_file, required=True)
    prompt_text = prepend_file_references(
        prompt_text,
        args.context_file or [],
        cwd=cwd,
        header="=== UPDATED LOCAL CONTEXT FILES (READ DIRECTLY FROM DISK) ===",
        strict_exists=False,
    )

    cmd = [codex_bin, "exec", "resume"]
    add_common_exec_flags(
        cmd=cmd,
        model=model,
        effort=effort,
        sandbox=args.sandbox,
        supports_sandbox_flag=False,
        worktree=args.worktree,
        images=args.image or [],
        ephemeral=args.ephemeral,
        output_file=args.output_file,
        service_tier=service_tier,
    )
    if target == "--last":
        cmd.append("--last")
    else:
        cmd.append(target)
    cmd.append("-")

    result = run_codex_jsonl(cmd, cwd=cwd, prompt_text=prompt_text, stream_progress=not args.quiet_progress)
    effective_tid = result["thread_id"] or ("" if target == "--last" else target)
    alias = args.name or (prev_meta.get("alias") if prev_meta else None)
    if effective_tid and not args.ephemeral:
        record_session(
            thread_id=effective_tid,
            alias=alias,
            role=role,
            model=model,
            effort=effort,
            cwd=cwd,
            prompt_preview=prompt_text,
            action="resume",
            service_tier=service_tier,
        )
    emit_result(result, role, model, effort, args.sandbox, cwd, alias, args.json_output, service_tier=service_tier)
    return 0 if result["ok"] else (result["exit_code"] or 1)


def cmd_fork(args: argparse.Namespace) -> int:
    codex_bin = find_codex_bin()
    target, prev_meta = resolve_session(args.session)
    if target == "--last":
        raise ValueError("Cannot fork 'last' without a tracked session ID; pass an explicit alias or thread_id.")
    cwd_raw = args.cwd or (prev_meta.get("cwd") if prev_meta else None) or os.getcwd()
    cwd = str(Path(cwd_raw).expanduser().resolve())
    role, model, effort, service_tier = resolve_model_and_effort(
        args.role,
        args.model,
        args.effort,
        fallback_role="code",
        prev_meta=prev_meta,
        service_tier_override=args.service_tier,
    )
    prompt_text = read_prompt(args.prompt, args.prompt_file, required=True)
    prompt_text = prepend_file_references(
        prompt_text,
        args.context_file or [],
        cwd=cwd,
        header="=== LOCAL CONTEXT FILES (READ DIRECTLY FROM DISK) ===",
        strict_exists=False,
    )

    cmd = [codex_bin, "exec", "fork"]
    add_common_exec_flags(
        cmd=cmd,
        model=model,
        effort=effort,
        sandbox=args.sandbox,
        supports_sandbox_flag=False,
        worktree=args.worktree,
        images=args.image or [],
        ephemeral=args.ephemeral,
        output_file=args.output_file,
        service_tier=service_tier,
    )
    cmd.extend([target, "-"])

    result = run_codex_jsonl(cmd, cwd=cwd, prompt_text=prompt_text, stream_progress=not args.quiet_progress)
    if result["thread_id"] and not args.ephemeral:
        record_session(
            thread_id=result["thread_id"],
            alias=args.name,
            role=role,
            model=model,
            effort=effort,
            cwd=cwd,
            prompt_preview=prompt_text,
            action="fork",
            service_tier=service_tier,
        )
    emit_result(result, role, model, effort, args.sandbox, cwd, args.name, args.json_output, service_tier=service_tier)
    return 0 if result["ok"] else (result["exit_code"] or 1)


def cmd_review(args: argparse.Namespace) -> int:
    codex_bin = find_codex_bin()
    cwd = str(Path(args.cwd).expanduser().resolve())
    role, model, effort, service_tier = resolve_model_and_effort(
        args.role,
        args.model,
        args.effort,
        fallback_role="think",
        default_effort_override="high",
        service_tier_override=args.service_tier,
    )
    prompt_text = read_prompt(args.prompt, args.prompt_file, required=False)

    cmd = [codex_bin, "exec", "review"]
    if args.uncommitted:
        cmd.append("--uncommitted")
    if args.base:
        cmd.extend(["--base", args.base])
    if args.commit:
        cmd.extend(["--commit", args.commit])
    if args.title:
        cmd.extend(["--title", args.title])

    add_common_exec_flags(
        cmd=cmd,
        model=model,
        effort=effort,
        sandbox=args.sandbox,
        supports_sandbox_flag=False,
        worktree=args.worktree,
        images=[],
        ephemeral=args.ephemeral,
        output_file=args.output_file,
        service_tier=service_tier,
    )
    if prompt_text:
        cmd.append("-")

    result = run_codex_jsonl(
        cmd,
        cwd=cwd,
        prompt_text=prompt_text if prompt_text else None,
        stream_progress=not args.quiet_progress,
    )
    if result["thread_id"] and not args.ephemeral:
        record_session(
            thread_id=result["thread_id"],
            alias=args.name,
            role=role,
            model=model,
            effort=effort,
            cwd=cwd,
            prompt_preview=prompt_text or "(code review)",
            action="review",
            service_tier=service_tier,
        )
    emit_result(result, role, model, effort, args.sandbox, cwd, args.name, args.json_output, service_tier=service_tier)
    return 0 if result["ok"] else (result["exit_code"] or 1)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="codex_node.py",
        description="Antigravity x Codex Research dual-brain bridge",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_doc = sub.add_parser("doctor", help="Inspect Codex CLI availability and role routing")
    p_doc.set_defaults(func=cmd_doctor)

    p_ses = sub.add_parser("sessions", help="List recent tracked codex-research sessions")
    p_ses.add_argument("--limit", type=int, default=20)
    p_ses.add_argument("--json-output", action="store_true")
    p_ses.set_defaults(func=cmd_sessions)

    def add_shared_args(
        p: argparse.ArgumentParser,
        default_role: Optional[str],
        default_cwd: Optional[str],
        include_sandbox: bool = True,
        include_worktree: bool = True,
    ) -> None:
        p.add_argument("--role", choices=list(ROLE_DEFAULTS.keys()), default=default_role)
        p.add_argument("--model", help="Explicit Codex model slug override")
        p.add_argument("--effort", choices=VALID_EFFORTS, help="Reasoning effort override")
        p.add_argument("--service-tier", choices=VALID_SERVICE_TIERS, help="Codex service_tier override (default=non-fast, priority=Fast)")
        if include_sandbox:
            p.add_argument("--sandbox", choices=VALID_SANDBOXES, default="full")
        p.add_argument("--cwd", default=default_cwd, help="Working directory for Codex")
        p.add_argument("--name", help="Human-friendly alias to store for this thread")
        if include_worktree:
            p.add_argument("--worktree", action="store_true", help="Run in an isolated Git worktree")
        p.add_argument("--ephemeral", action="store_true", help="Do not persist session to disk")
        p.add_argument("--prompt", help="Prompt text (use '-' or omit with piped stdin)")
        p.add_argument("--prompt-file", help="Read prompt text from a file")
        p.add_argument("-o", "--output-file", help="Write final agent message to a file")
        p.add_argument("--json-output", action="store_true", help="Emit JSON result to stdout")
        p.add_argument("--quiet-progress", action="store_true", help="Silence stderr progress logs")

    p_run = sub.add_parser("run", help="Start a new Codex thread")
    add_shared_args(p_run, default_role="code", default_cwd=os.getcwd())
    p_run.add_argument("--context-file", action="append", default=[], help="Local file Codex should read first (repeatable)")
    p_run.add_argument("--add-dir", action="append", default=[], help="Extra writable dir (repeatable)")
    p_run.add_argument("-i", "--image", action="append", default=[], help="Attach image (repeatable)")
    p_run.set_defaults(func=cmd_run)

    p_aud = sub.add_parser("audit", help="Cold independent read-only audit/review (Astra xhigh, read-only)")
    add_shared_args(p_aud, default_role="think", default_cwd=os.getcwd(), include_sandbox=False, include_worktree=False)
    p_aud.add_argument("--file", action="append", default=[], help="Target artifact/code path to audit (repeatable)")
    p_aud.add_argument("-i", "--image", action="append", default=[], help="Attach image (repeatable)")
    p_aud.set_defaults(func=cmd_audit)

    p_res = sub.add_parser("resume", help="Continue an existing Codex thread by alias, UUID, or 'last'")
    p_res.add_argument("session", help="Session alias, thread_id UUID, or 'last'")
    add_shared_args(p_res, default_role=None, default_cwd=None)
    p_res.add_argument("--context-file", action="append", default=[], help="Updated local file to read (repeatable)")
    p_res.add_argument("-i", "--image", action="append", default=[], help="Attach image (repeatable)")
    p_res.set_defaults(func=cmd_resume)

    p_fork = sub.add_parser("fork", help="Fork an existing Codex thread into a new branch")
    p_fork.add_argument("session", help="Session alias or thread_id UUID to fork")
    add_shared_args(p_fork, default_role=None, default_cwd=None)
    p_fork.add_argument("--context-file", action="append", default=[], help="Local file to read (repeatable)")
    p_fork.add_argument("-i", "--image", action="append", default=[], help="Attach image (repeatable)")
    p_fork.set_defaults(func=cmd_fork)

    p_rev = sub.add_parser("review", help="Run Codex code review against a repository")
    add_shared_args(p_rev, default_role="think", default_cwd=os.getcwd())
    p_rev.add_argument("--uncommitted", action="store_true", help="Review uncommitted changes")
    p_rev.add_argument("--base", help="Review changes against base branch")
    p_rev.add_argument("--commit", help="Review a specific commit SHA")
    p_rev.add_argument("--title", help="Optional title for review summary")
    p_rev.set_defaults(func=cmd_review)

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
