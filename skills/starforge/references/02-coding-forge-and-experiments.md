# Module 02 — The `Hydrogen` × `Sol` Coding Forge & `Terra` Experiment Watchtower

Use this module for **Track B (implementing an idea / building or fixing code)** and **Track C (claim-driven experiment planning, sanity-first auto-debug, and supervised execution)**.

---

## Part A: Spine-First Implementation & Assumption Ledger (`Neon` Frames First)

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

## Part B: The `Hydrogen` × `Sol` Dual-Coding & Mutual Bug-Review Protocol

### Why Pair `Hydrogen` (Gemini) with `Sol` (GPT-6.2-Sol)?
- **`Sol` (`gpt-6.2-sol`, `high` → `xhigh`/`max`/`ultra`)**: Relentless, thorough, detail-obsessed autonomous builder & debugger — excels at deep multi-file implementations, tricky CUDA/PyTorch/runtime bugs, and exhaustive test fixes.
- **`Hydrogen` (`High`, Gemini via `swarm`)**: Fast, clean, expressive structural coder & sharp reviewer — excels at spotting awkward abstractions, hidden spec drift, off-by-one/logic bugs, and rapid modular prototyping.
- **Mutual Restraint**: Neither coder self-approves! Every substantial diff written by one family is inspected by the other family before `Neon` signs off and commits.

### Three Operating Patterns (Chosen by `Neon`)

| Pattern | Best For | Workflow |
| :--- | :--- | :--- |
| **1. `Sol` Builds → `Hydrogen` Cross-Reviews** *(Default for heavy ML/systems/debug)* | Complex training loops, multi-file refactors, tricky bug fixes | 1. `Neon` writes crisp Task Brief + `ASSUMPTIONS.md` → dispatches `Sol` (`codex_node.py run --role code --effort high`, full permissions).<br>2. `Neon` spawns/pings `hydrogen` (`swarm`, `Hydrogen High`, `workspace:"inherit"`, read-only review brief) to inspect `git diff`, test coverage, tensor shapes, edge cases, and alignment with `PROPOSAL.md`.<br>3. Blocking bugs found? `Neon` relays exact `file:line` findings back to `Sol` via `codex_node.py resume` (escalating to `xhigh`/`ultra` if stubborn) until `Hydrogen` signs off! |
| **2. `Hydrogen` Builds → `Sol` Audits & Hardens** | Clean new module scaffolds, data utilities, analysis pipelines, rapid prototypes | 1. `Neon` briefs `hydrogen` (`swarm`, `Hydrogen High`, `workspace:"inherit"` when `Sol` is idle) to build clean, idiomatic code + basic tests.<br>2. `Neon` dispatches `Sol` (`codex_node.py run --role code --effort high`) to audit line-by-line for hidden edge cases, numerical stability, silent broadcasting bugs, and write/run stress tests + patches. |
| **3. Parallel Split + Mutual Review** | Two disjoint modules / independent scripts in one sprint | 1. `Hydrogen` works in `swarm` `workspace:"share"` (commits to its branch); `Sol` works in `codex_node.py --worktree` (or disjoint directory).<br>2. Once both finish, `Hydrogen` reviews `Sol`'s diff and `Sol` reviews `Hydrogen`'s diff.<br>3. `Neon` merges both branches, runs unified tests, kills temporary worktrees, and checkpoints Git! |

### End-of-Build Cold Silent-Assumption Sweep (`Astra`)
After all rungs pass and `Hydrogen` ↔ `Sol` review is clean, run `codex_node.py audit --effort xhigh` (`gpt-6.2-astra`, `read-only`) on the `git diff` + `research/ASSUMPTIONS.md` to catch any undeclared `interface`/`semantic` assumptions (added to `ASSUMPTIONS.md` with `Source: sweep`).

---

## Part C: Claim-Driven Experiment Plan (`Neon` + `Astra`)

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
  1. **Patch 1**: `Sol` (`high`) diagnoses full traceback/logs and patches.
  2. **Patch 2**: Escalate `Sol` (`xhigh`/`max`) on the same thread; if unclear, pull `Hydrogen` or `Astra` (`xhigh`) for a second opinion on root cause before patching.
  3. **Clean Reimplement 1 & 2**: If 2 patches fail on the same bug, stop layering band-aids — delete ONLY the broken newly-generated script/scaffolding and reimplement cleanly from `PROPOSAL.md` + `EXPERIMENT_PLAN.md`. **Never delete user source code, data, `research/*.md`, or prior results.**
  4. **Exhausted / Identical Failure**: Stop and escalate to the user — 2 identical clean failures usually indicate a plan, data, or environment flaw.

### 3. Supervised Execution & Monitoring (`Terra` — `gpt-6.1-terra`)
Delegate long training runs, evals, and multi-seed queues to **`Terra`** via `codex_node.py run --role exec`:
- Effort allocation: `low` (quick checks/logs/metrics), `medium` (single runs/test suites), `high`+ (multi-stage queues, OOM-aware retries, complex recovery).
- Run asynchronously with `NotificationTimeoutSeconds` (`600`–`1800`) — **never poll in a loop**.
- `Terra`'s checklist on every watched run:
  - GPU utilization & VRAM headroom (`nvidia-smi`), no hung/zombie workers
  - Early NaN / Inf / loss divergence / stalled-checkpoint detection
  - Exact raw output JSON/CSV/log paths and measured metrics returned verbatim
- **`Neon` Chronicler Handoff**: As soon as `Terra` reports back, `Neon` updates `research/EXPERIMENT_INDEX.md`, `RESEARCH_STATE.md`, and `research/FINDINGS.md`, then runs `research_state.py checkpoint`.
