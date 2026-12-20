"""Offline CLI and registry tests for the StarForge session gate."""

import io
import json
import os
import shlex
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/starforge/scripts"))
import session_gate as gate


class SessionGateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.codex = self.root / "codex.json"
        self.agy = self.root / "agy.json"
        env = patch.dict(os.environ, CODEX_COLLAB_STATE_FILE=str(self.codex),
                         AGY_COLLAB_STATE_FILE=str(self.agy), AGY_BIN="agy")
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("STARFORGE_GATE_MODEL", None)
        run = patch.object(subprocess, "run")
        self.run_agy = run.start()
        self.addCleanup(run.stop)

    def cli(self, *args, error=False):
        out, err = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", ["session_gate.py", *args]), redirect_stdout(out), redirect_stderr(err):
            code = gate.main()
        self.assertEqual(code, 1 if error else 0, err.getvalue())
        if error:
            self.assertEqual(out.getvalue(), "")
            return err.getvalue()
        return json.loads(out.getvalue()) if "--json-output" in args else out.getvalue()

    def reply(self, **fields):
        data = dict(conversation_id="a1", status="SUCCESS", response="READY\n")
        data.update(fields)
        self.run_agy.return_value = subprocess.CompletedProcess([], 0, json.dumps(data), "")

    def verdict(self, action, target):
        result = dict(decision=action, target=target, context_gain="gain", inertia_risk="risk")
        self.reply(response=json.dumps(result) + "\n", structured_output=result)

    def test_combined_candidates_order_limit_and_cwd(self):
        self.codex.write_text(json.dumps({"sessions": [
            dict(thread_id="t1", updated_at="2026-04-03", cwd=str(self.root)),
            dict(thread_id="t2", updated_at="2026-04-01", cwd="/other")]}))
        self.agy.write_text(json.dumps({"sessions": [
            dict(conversation_id="a1", updated_at="2026-04-02", cwd=str(self.root))]}))
        rows = self.cli("candidates", "--limit", "2", "--json-output")
        self.assertEqual([r["backend"] for r in rows], ["codex", "agy"])
        self.assertEqual(rows, self.cli("candidates", "--cwd", str(self.root), "--json-output"))
        self.assertIn("t2", self.cli("candidates", "--backend", "codex"))
        self.run_agy.assert_not_called()

    def test_untracked_agy_oldest_first_and_deduplication(self):
        old = "00000000-0000-4000-8000-000000000001"
        recent = "00000000-0000-4000-8000-000000000002"
        self.agy.write_text(json.dumps({"sessions": [dict(conversation_id=old, alias="known")]}))
        first = f"{old}  640.0 KB  2026-12-15 04:04  idle    old name\n"
        last = f"{recent}  576.0 KB  2026-12-20 10:38  idle    Reply with READY\n"
        self.run_agy.return_value = subprocess.CompletedProcess([], 0, first + last)
        rows = self.cli("candidates", "--include-untracked-agy", "--limit", "1", "--json-output")
        self.run_agy.assert_called_once()
        self.assertEqual(self.run_agy.call_args.args[0],
                         ["agy", "conversations", "list", "--sort", "age", "--limit", "0"])
        self.assertEqual([r["conversation_id"] for r in rows], [recent])
        self.assertFalse(rows[0]["tracked"])
        self.assertEqual(rows[0]["last_prompt"], "Reply with READY")
        rows = self.cli("candidates", "--include-untracked-agy", "--json-output")
        self.assertEqual([r["conversation_id"] for r in rows], [recent, old])
        self.assertEqual(rows[1]["alias"], "known")

    def test_zero_limit_skips_registries_and_agy(self):
        self.codex.write_text("invalid")
        rows = self.cli("candidates", "--include-untracked-agy", "--limit", "0", "--json-output")
        self.assertEqual(rows, [])
        self.run_agy.assert_not_called()

    def test_audit_never_reads_history(self):
        self.codex.write_text("invalid")
        result = self.cli("decide", "--backend", "codex", "--task", "check", "--role", "audit",
                          "--candidate", "executor", "--json-output")
        self.assertEqual((result["decision"], result["target"]), ("FRESH", ""))
        self.assertEqual(result["context_gain"], "None (zero-context audit must not see executor narrative).")
        self.assertEqual(result["inertia_risk"], "High: prior history contaminates independent cold audit.")
        self.assertEqual(shlex.split(result["recommended_command"])[2], "audit")
        self.run_agy.assert_not_called()

    def test_no_candidates_for_current_project(self):
        self.agy.write_text(json.dumps({"sessions": [dict(conversation_id="a1", cwd="/elsewhere")]}))
        result = self.cli("decide", "--backend", "agy", "--task", "implement", "--json-output")
        self.assertEqual((result["decision"], result["target"]), ("FRESH", ""))
        self.assertEqual(result["context_gain"], "No prior tracked session available.")
        self.assertEqual(result["inertia_risk"], "None.")
        self.assertNotIn("--session", result["recommended_command"])
        self.run_agy.assert_not_called()

    def test_gate_uses_five_most_recent_matches_and_structured_output(self):
        sessions = [dict(thread_id=f"t{i}", cwd=os.getcwd(), updated_at=f"2026-01-0{i}") for i in range(1, 8)]
        sessions.append(dict(thread_id="other", cwd="/other", updated_at="2026-01-09"))
        self.codex.write_text(json.dumps({"sessions": sessions}))
        self.verdict("FORK", "t7")
        task = "branch 'A' && echo $HOME"
        result = self.cli("decide", "--backend", "codex", "--task", task, "--json-output")
        command = self.run_agy.call_args.args[0]
        self.assertEqual(command[:9], ["agy", "--model", "gemini-helium-xhigh", "--effort", "xhigh",
                                       "--disable-slash-commands", "--output-format", "json", "--json-schema"])
        schema = json.loads(command[9])
        self.assertNotIn("", schema["properties"]["target"].get("enum", []))
        payload = json.loads(command[-1][len(gate.GATE_PROMPT):])
        self.assertEqual([r["thread_id"] for r in payload["candidates"]], ["t7", "t6", "t5", "t4", "t3"])
        recommended = shlex.split(result["recommended_command"])
        self.assertEqual(recommended[2:4], ["fork", "t7"])
        self.assertEqual(recommended[-1], task)

    def test_explicit_alias_task_file_and_model_override(self):
        self.codex.write_text(json.dumps({"sessions": [dict(thread_id="t1", cwd="/other")],
                                         "aliases": {"review": "t1"}}))
        task = self.root / "task file"
        task.write_text("follow up")
        os.environ["STARFORGE_GATE_MODEL"] = "test-model"
        self.verdict("RESUME", "review")
        result = self.cli("decide", "--backend", "codex", "--candidate", "review",
                          "--task-file", str(task), "--json-output")
        command = self.run_agy.call_args.args[0]
        self.assertEqual(command[2], "test-model")
        self.assertIn("follow up", command[-1])
        self.assertIn("t1", command[-1])
        recommended = shlex.split(result["recommended_command"])
        self.assertEqual(recommended[2:4], ["resume", "review"])
        self.assertEqual(recommended[-2:], ["--prompt-file", str(task)])

    def test_stdin_task_is_preserved_in_recommended_command(self):
        task = "Review 'A' and $B\nCheck both outputs.\n"
        with patch.object(sys, "stdin", io.StringIO(task)):
            result = self.cli("decide", "--backend", "agy", "--task", "-", "--json-output")
        self.assertEqual(shlex.split(result["recommended_command"])[-2:], ["--prompt", task])

    def test_agy_fork_maps_to_fresh_and_resume_uses_session(self):
        args = ["decide", "--backend", "agy", "--candidate", "a1", "--task", "go", "--json-output"]
        self.verdict("FORK", "a1")
        result = self.cli(*args)
        self.assertEqual((result["decision"], result["target"]), ("FRESH", ""))
        self.assertNotIn("--session", result["recommended_command"])
        self.verdict("RESUME", "a1")
        result = self.cli(*args)
        self.assertEqual(shlex.split(result["recommended_command"])[2:5], ["agy-exec", "--session", "a1"])

    def test_reject_unoffered_target(self):
        self.verdict("RESUME", "invented")
        err = self.cli("decide", "--backend", "agy", "--task", "go", "--candidate", "a1", error=True)
        self.assertIn("Unknown gate target", err)

    def test_empty_alias_cannot_authorize_empty_target(self):
        self.codex.write_text(json.dumps({"sessions": [dict(thread_id="t1", alias="")]}))
        for action in ("RESUME", "FORK"):
            with self.subTest(action=action):
                self.verdict(action, "")
                err = self.cli("decide", "--backend", "codex", "--candidate", "t1", "--task", "go", error=True)
                self.assertIn("Unknown gate target", err)

    def test_malformed_gate_result_fails_explicitly(self):
        for fields in ({}, {"structured_output": {"decision": "RESUME"}}):
            with self.subTest(fields=fields):
                self.reply(**fields)
                err = self.cli("decide", "--backend", "codex", "--candidate", "t1", "--task", "go", error=True)
                self.assertIn("Invalid structured_output from agy", err)

    def test_new_and_resumed_turns(self):
        self.reply()
        prompt = self.root / "input"
        prompt.write_text("read\nthis")
        out = self.cli("agy-exec", "--name", "work", "--model", "helium", "--effort", "high",
                       "--mode", "plan", "--prompt-file", str(prompt), "--cwd", str(self.root))
        self.assertEqual(out, "READY\n")
        self.assertEqual(self.run_agy.call_args.kwargs["cwd"], str(self.root))
        self.assertEqual(self.run_agy.call_args.args[0], [
            "agy", "--model", "helium", "--effort", "high", "--mode", "plan",
            "--output-format", "json", "-p", "read\nthis"])
        first = json.loads(self.agy.read_text())["sessions"][0]
        self.assertEqual((first["last_action"], first["last_prompt"]), ("run", "read this"))
        result = self.cli("agy-exec", "--session", "work", "--prompt", "next", "--effort", "xhigh",
                          "--dangerously-skip-permissions", "--json-output")
        self.assertEqual(self.run_agy.call_args.args[0], [
            "agy", "--resume", "a1", "--model", "helium", "--effort", "xhigh",
            "--dangerously-skip-permissions", "--output-format", "json", "-p", "next"])
        self.assertEqual(result["response"], "READY\n")
        state = json.loads(self.agy.read_text())
        self.assertEqual(state["aliases"], {"work": "a1"})
        entry, = state["sessions"]
        self.assertEqual(entry["created_at"], first["created_at"])
        self.assertEqual((entry["turns"], entry["alias"], entry["last_action"]), (2, "work", "resume"))
        self.assertEqual((entry["last_prompt"], entry["effort"], entry["cwd"]), ("next", "xhigh", os.getcwd()))

    def test_alias_reassignment_and_raw_id(self):
        self.reply()
        self.cli("agy-exec", "--session", "a1", "--name", "debug", "--prompt", "one")
        self.assertEqual(self.run_agy.call_args.args[0][1:3], ["--resume", "a1"])
        self.reply(conversation_id="a2")
        self.cli("agy-exec", "--name", "debug", "--prompt", "two")
        self.cli("agy-exec", "--session", "debug", "--prompt", "three")
        self.assertEqual(self.run_agy.call_args.args[0][1:3], ["--resume", "a2"])
        state = json.loads(self.agy.read_text())
        self.assertIsNone(state["sessions"][0]["alias"])
        self.assertEqual(state["aliases"]["debug"], "a2")

    def test_failed_turns_do_not_create_registry(self):
        self.run_agy.return_value = subprocess.CompletedProcess([], 3, "", "quota exhausted")
        self.assertIn("quota exhausted", self.cli("agy-exec", "--prompt", "go", error=True))
        self.reply(status="FAILED")
        self.assertIn("FAILED", self.cli("agy-exec", "--prompt", "go", error=True))
        self.reply(conversation_id="")
        self.assertIn("conversation_id", self.cli("agy-exec", "--prompt", "go", error=True))
        self.reply(response=None)
        self.assertIn("response", self.cli("agy-exec", "--prompt", "go", error=True))
        self.assertFalse(self.agy.exists())

    def test_corrupt_registry_and_failed_replace_preserve_original(self):
        self.reply()
        self.agy.write_text("{")
        self.cli("agy-exec", "--prompt", "go", error=True)
        self.assertEqual(self.agy.read_text(), "{")
        original = '{"sessions":[],"aliases":{}}'
        self.agy.write_text(original)
        with patch.object(os, "replace", side_effect=OSError("write failed")):
            self.assertIn("write failed", self.cli("agy-exec", "--prompt", "go", error=True))
        self.assertEqual(self.agy.read_text(), original)
        self.assertEqual(list(self.root.glob(".agy_collab_*")), [])

    def test_concurrent_registry_updates_keep_all_turns(self):
        args = gate.build_parser().parse_args(["agy-exec", "--session", "a1", "--name", "work"])
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda i: gate.record_agy("a1", args, str(i)), range(12)))
        state = json.loads(self.agy.read_text())
        entry, = state["sessions"]
        self.assertEqual(entry["turns"], 12)
        self.assertEqual(state["aliases"], {"work": "a1"})


if __name__ == "__main__":
    unittest.main()
