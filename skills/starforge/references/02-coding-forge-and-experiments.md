# Module 02 — The `Astra (high)` × `Neon-High` Coding Forge, `Helium-XHigh` Session Gate & `Terra` / `Helium-XHigh` Watchtower

Use this module for **Track B (implementing an idea / building or fixing code)** and **Track C (claim-driven experiment planning, sanity-first auto-debug, and supervised execution)**.

---

## Part A: Spine-First Implementation & Assumption Ledger (`Carbon High` Frames First)

Before writing code for any non-trivial feature or idea, enforce two invariants:

1. **Declare Before You Act (`research/ASSUMPTIONS.md`)**:
   - Every under-determined decision that changes an **`interface`** (API, config keys, checkpoint schema) or a **`semantic`** meaning (eval split, metric definition/normalization, baseline config, stopping rule) gets a row in `research/ASSUMPTIONS.md` **BEFORE** the code that depends on it exists.
   - Internal variable names and local formatting do NOT get rows.
   - Schema: `| ID | Under-determined Question | Chosen Default | Class (interface/semantic) | Source (user/default/sweep) | Override Site |`.
2. **Spine Before Features (`F0` → `F1..Fn`)**:
   - **`F0` (Walking Skeleton)**: Thinnest runnable path from real entry point → input → core step → verifiable output artifact.
   - Stubs are allowed in `F0` ONLY if tagged `# PLACEHOLDER: <real rung>` and NEVER written to real result files (`*_smoke.json` or `PLACEHOLDER_` keys only).
   - `F0` MUST pass (`exit 0` + artifact verified) before adding `F1..Fn`, and every new rung must keep all earlier rungs green.

---

## Part B: The `Astra (high)` × `Neon-High` Dual-Family Coding & Anti-Defensive Review Protocol

### Why Pair `Astra` (`gpt-6.3-astra`, `high`, non-fast) with `Neon High` (Gemini)?
- **`Astra` (`gpt-6.3-astra`, `high`, standard `service_tier="default"`, NEVER Fast)**: Primary autonomous builder, debugger, and refactorer — excels at clean multi-file implementations, tricky CUDA/PyTorch/simulator bugs, and focused test fixes.
- **`Neon High` (`gemini-4-neon-high`, dedicated `swarm` reviewer `neon-review`)**: Mandatory independent cross-family code reviewer using [scripts/neon-review.txt](../scripts/neon-review.txt) — checks correctness, regressions, data integrity, test coverage, AND a standalone **「无效防御性代码」 (Unnecessary Defensive Code)** audit.
- **Anti-Defensive-Code Guardrail**: GPT models tend to over-add redundant `isinstance`/None/bounds checks, unreachable branches, layered `try/except` blocks that swallow errors or return fake-success fallbacks, and speculative compatibility wrappers/flags. `Neon High` MUST explicitly flag every redundant guard with `file:line`, existing upstream guarantee, minimal removal/merge advice, and verification command (while preserving genuine boundary guards for untrusted inputs, permissions, corrupted files, network, and resource cleanup).
- **Mutual Restraint**: Neither coder self-approves! Every substantial diff written by `Astra (high)` is reviewed by `Neon High`, fixes go back to `Astra (high)`, and `Neon High` re-verifies the revised diff before `Carbon High` signs off and commits.
- **`Helium XHigh` Session-Continuity Gate (`RESUME` vs `FORK` vs `FRESH`)**: Before invoking `codex` CLI (`codex_node.py`) or `agy` CLI (`session_gate.py agy-exec`) / Swarm workers, have **`Helium XHigh` (`gemini-helium-xhigh` — `@helium` on `swarm` or `session_gate.py decide`)** weigh **Historical Context Gain** against **Cognitive Inertia Risk**:
  - **`RESUME`** (`codex_node.py resume <alias>` / `session_gate.py agy-exec --session <alias>` / existing `@neon-review`): Use for iterative review-fix-reverify loops on the same rung, multi-step root-cause debugging on the same failure, or Round 2/3 of the same debate.
  - **`FORK`** (`codex_node.py fork <alias>` / `swarm add ... fork:"<member>"`): Use when branching an alternative implementation or hypothesis from shared setup without anchoring the parent session.
  - **`FRESH`** (`codex_node.py run` / fresh `session_gate.py agy-exec --name <alias>` / fresh `swarm add`): Use for every cold audit (`audit`), Clean Reimplement after 2 failed debug patches (breaks tunnel vision!), bloated sessions (`> 6–8` turns), or transitioning to a new unrelated rung/module.

### Three Operating Patterns (Chosen by `Carbon High`)

| Pattern | Best For | Workflow |
| :--- | :--- | :--- |
| **1. `Astra (high)` Builds → `Neon High` Reviews (Anti-Defensive Audit)** *(Default for all code)* | All training/eval pipelines, multi-file refactors, simulator harnesses, tricky bug fixes | 1. `Carbon High` writes crisp Task Brief + `ASSUMPTIONS.md` → dispatches `Astra` (`codex_node.py run --role code`, defaults to `gpt-6.3-astra` `high` `default`, full permissions). Explicitly tell `Astra` to write crisp, direct code without redundant defensive boilerplate.<br>2. `Neon High` (`neon-review` via `swarm`, `gemini-4-neon-high`, `workspace:"inherit"`) reviews the actual `git diff` + test outputs using `scripts/neon-review.txt` — reporting correctness/regressions AND a dedicated **「无效防御性代码」** section (`PASS` / `REVISE` / `NEEDS_CONTEXT`).<br>3. Any blocking bug OR unnecessary defensive code? `Carbon High` relays exact `file:line` findings back to `Astra (high)` via `codex_node.py resume` (staying on `high` `default`, escalating only if truly stuck), re-tests, and `Neon High` re-verifies the revised diff until `PASS`! |
| **2. `Carbon High` Scaffolds → `Astra (high)` Hardens → `Neon High` Re-Checks** | Rapid analysis scripts, data exploration prototypes | 1. `Carbon High` drafts a clean minimal scaffold.<br>2. `Astra (high)` (`--role code`) audits line-by-line for numerical/edge-case bugs and implements hardened tests.<br>3. `Neon High` re-checks `Astra`'s diff against `scripts/neon-review.txt`. |
| **3. Parallel Split + Mutual Review** | Two disjoint modules / independent scripts in one sprint | 1. `neon-review` (`gemini-4-neon-high`) works in `swarm` `workspace:"share"`; `Astra (high)` works in `codex_node.py --worktree` (or disjoint directory).<br>2. Once both finish, `Neon High` reviews `Astra`'s diff (`neon-review.txt`) and `Astra` reviews `Neon`'s diff.<br>3. `Carbon High` merges both branches, runs unified tests, kills temporary worktrees, and checkpoints Git! |

### End-of-Build Cold Silent-Assumption Sweep (`Astra` `read-only`)
After all rungs pass and `Astra (high)` ↔ `Neon High` review is `PASS`, run `codex_node.py audit --effort xhigh` (`gpt-6.3-astra`, `read-only`, `default`) on the `git diff` + `research/ASSUMPTIONS.md` to catch any undeclared `interface`/`semantic` assumptions (added to `ASSUMPTIONS.md` with `Source: sweep`).

---

## Part C: Claim-Driven Experiment Plan (`Carbon High` + `Astra`)

Keep `research/EXPERIMENT_PLAN.md` compact (<= 5 core blocks) and strictly claim-driven:
1. Freeze **Primary Claim (`C1`)**, optional Supporting Claim (`C2`), **Anti-Claims to rule out**, and **Minimum Convincing Evidence**.
2. Label every block `MUST-RUN` vs `NICE-TO-HAVE`, specifying: Claim tested, Split/Protocol, Compared systems, Decisive metrics + units, Hyperparameters & seeds, Success criterion, Failure interpretation.
3. Enforce Milestone Order: **M0 Sanity → M1 Strongest Baseline → M2 Main Method → M3 Decisive Ablations & Multi-Seed**.
4. Pre-populate `research/EXPERIMENT_INDEX.md` with planned Run IDs (`R001`, ...) in `TODO` status.

---

## Part D: Pre-Run Audit, Auto-Debug Budget & `Terra` Watchtower

### 1. Pre-Deployment Code Review (`Astra` `xhigh`, `read-only`)
Before burning GPU hours, run `codex_node.py audit --effort xhigh` on the training + eval scripts + `EXPERIMENT_PLAN.md`:
- Hyperparameters match plan, seeds fixed, parseable JSON/CSV outputs.
- **CRITICAL**: Evaluation loads real dataset Ground Truth (never another model's output or leaked labels).

### 2. Sanity-First & Structured Auto-Debug Budget (2 Patches + 2 Reimplements)
Launch **M0 (Sanity)** first via **`Terra`** (`codex_node.py run --role exec --effort low` or `medium`).

If a run crashes:
- **Environment / Auth / Hardware / Missing Data**: Stop immediately and report the exact blocker (do not rewrite training code to fix missing credentials or dead network!).
- **Code / Config Bug (Budget: 2 Patches + 2 Clean Reimplements)**:
  1. **Patch 1**: `Astra` (`--role code`, `high`, `default`) diagnoses full traceback/logs and patches; `Neon High` reviews diff.
  2. **Patch 2**: Stay on `Astra` (`high` or escalate `xhigh`) on the same thread; if unclear, pull `Neon High` or `Astra` (`xhigh` think) for a second opinion on root cause before patching.
  3. **Clean Reimplement 1 & 2**: If 2 patches fail on the same bug, stop layering band-aids — delete ONLY the broken newly-generated script/scaffolding and reimplement cleanly from `PROPOSAL.md` + `EXPERIMENT_PLAN.md`. **Never delete user source code, data, `research/*.md`, or prior results.**
  4. **Exhausted / Identical Failure**: Stop and escalate to the user — 2 identical clean failures usually indicate a plan, data, or environment flaw.

### 3. Supervised Execution & Monitoring (`Terra` — `gpt-6.1-terra` + `Helium XHigh` — `gemini-helium-xhigh`)
Delegate long training runs, evals, and multi-seed queues to **`Terra`** via `codex_node.py run --role exec` (and use **`Helium XHigh`** via `@helium` on `swarm` or `session_gate.py` for Antigravity-side watching, log checks, and session-continuity gating):
- Effort allocation: `low` (quick checks/logs/metrics), `medium` (single runs/test suites), `high`+ (multi-stage queues, OOM-aware retries, complex recovery).
- Run asynchronously with `NotificationTimeoutSeconds` (`600`–`1800`) — **never poll in a loop**.
- `Terra`'s checklist on every watched run:
  - GPU utilization & VRAM headroom (`nvidia-smi`), no hung/zombie workers
  - Early NaN / Inf / loss divergence / stalled-checkpoint detection
  - Exact raw output JSON/CSV/log paths and measured metrics returned verbatim
- **`Carbon High` Chronicler Handoff**: As soon as `Terra` reports back, `Carbon High` updates `research/EXPERIMENT_INDEX.md`, `RESEARCH_STATE.md`, and `research/FINDINGS.md`, then runs `research_state.py checkpoint`.
