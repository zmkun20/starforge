---
name: starforge
description: >-
  StarForge — unified tri-family research & engineering system fusing Gemini
  (Carbon High as global conductor, Markdown chronicler & plain-language digest
  author; Neon High as dedicated independent anti-defensive code reviewer;
  Neon-XHigh & Carbon High as thinkers; Helium XHigh as AGY watchtower &
  session-continuity gate deciding RESUME vs FORK vs FRESH before Codex/AGY CLI
  and subagent dispatches), Claude Opus 5.5 (claude-opus-5-5-high, exclusively
  for ideation, plan locking & twice-daily periodic reviews), and Codex/GPT
  (gpt-6.3-astra xhigh non-fast as rigorous thinker/auditor; gpt-6.3-astra high
  non-fast as primary coder/debugger/refactorer paired with mandatory Neon High
  independent diff review & anti-defensive-code check; gpt-6.1-terra Fast as
  runtime supervisor) with ARIS long-horizon scientific rigor (verified survey,
  4-thinker 3-round battles, twice-daily pre-digest reviews, Spine-First +
  Assumption Ledger, cross-family review, claim-driven experiments, cold
  integrity audits, disk-first Markdown memory, and safe Git checkpoints). Use
  for any substantive research exploration, idea implementation, experiment
  campaign, debugging, architectural debate, or multi-agent collaboration.
---

# StarForge — Tri-Family Research & Engineering OS

**Elements (`Neon` · `Carbon` · `Helium XHigh`) × Claude (`Opus 5.5`) × Cosmos (`Astra` · `Terra`)**

StarForge pairs Gemini's creative breadth, taste, and human-friendly communication with Claude Opus 5.5's structural critique and GPT/Codex's surgical rigor and autonomous execution — turning raw ideas into verified code, honest experiments, clean Git history, and crisp **Markdown** records (no unsolicited LaTeX papers, PDFs, or publication artwork).

## Scripts & On-Demand Reference Modules

Skill root (global install): `~/.gemini/config/plugins/codex-collab/skills/starforge/`

- **Codex Bridge**: [scripts/codex_node.py](./scripts/codex_node.py) — Drives `Astra` (`think` xhigh non-fast; `code` high non-fast), `Terra` (`exec` Fast), and cold read-only `audit` with adaptive effort (ceiling `xhigh`), named session reuse (`run` / `resume` / `fork`), and `--context-file` disk-first handoff.
- **Helium XHigh Session-Continuity Gate & Stateful `agy` CLI Bridge**: [scripts/session_gate.py](./scripts/session_gate.py) — Inspects tracked `codex` CLI & `agy` CLI conversations (`candidates`), uses **`Gemini Helium XHigh` (`gemini-helium-xhigh`)** to adjudicate **`RESUME` vs `FORK` vs `FRESH`** (`decide`, weighing historical context gain against cognitive inertia), and runs stateful aliased `agy` CLI turns (`agy-exec`).
- **Anti-Defensive Code Review Checklist**: [scripts/neon-review.txt](./scripts/neon-review.txt) — Mandatory `Neon High` independent review checklist for every `Astra (high)` diff, with a standalone 「无效防御性代码」 section.
- **State, Evidence & Safe Git**: [scripts/research_state.py](./scripts/research_state.py) — Non-destructive workspace `init`, resumable `done` vs `accepted` phase state, zero-LLM `check-evidence`, and binary/size-guarded Git `checkpoint`.
- **Verified Literature Fetcher**: [scripts/lit_fetch.py](./scripts/lit_fetch.py) — Live arXiv / OpenAlex / Semantic Scholar search & paper verification (fall back to `search_web` if external API TLS is blocked).

**Load ONLY the reference module(s) needed for the active stage**:
1. [references/01-ideation-and-battle.md](./references/01-ideation-and-battle.md) — Verified literature survey, **4-Thinker Thinking Battle Protocol**, calibrated novelty check, Problem Anchor & `Carbon High` synthesis.
2. [references/02-coding-forge-and-experiments.md](./references/02-coding-forge-and-experiments.md) — **`Astra` (`high`, non-fast) × `Neon-High` Coding & Anti-Defensive Review Protocol**, **`Helium XHigh` Session-Continuity Gate**, Spine-First + Assumption Ledger, Claim-Driven Experiment Plan, Sanity Auto-Debug (2 patches + 2 reimplements), **`Terra` / `Helium-XHigh`** supervised execution.
3. [references/03-review-audit-and-gates.md](./references/03-review-audit-and-gates.md) — Fan-Out vs Jury separation, **Mandatory Post-Experiment Codex CLI Anti-Optimism Verification Gate** (preserving `Helium XHigh` `RESUME`/`FORK`/`FRESH`), multi-round review loop (`medium`/`hard`/`nightmare`), Cold Experiment Integrity Audit (A–F), deterministic evidence pre-check + Result-to-Claim gate, Ablation Planner.
4. [references/04-workspace-git-and-memory.md](./references/04-workspace-git-and-memory.md) — **`Carbon High` Chronicler Protocol** (`RESEARCH_STATE.md` + `research/*.md`), comparable `EXPERIMENT_INDEX.md`, local file hygiene, prompt-craft patterns, Zhuang-Liu-Lab reporting enforcement, and safe Git checkpointing.
5. [references/05-zlab-writing-guide.md](./references/05-zlab-writing-guide.md) — **Zhuang Liu Lab Writing & Reporting Guide** (`zlab-princeton-internal/writing-guide`): mandatory clarity, anti-overclaim, anti-jargon, and formatting standards for ALL chat updates, daily reports, weekly digests, Markdown notes, and manuscripts.

---

## 1. How StarForge Spawns All Models (Tri-Family + Quota-Optimal Routing)

### A. Antigravity Native Swarm Models (Gemini + Claude Opus 5.5)
- **`Carbon` (`High`, `gemini-4-carbon-high`) — Main Conversation Conductor**:
  - Stays in the main session. Owns user communication, **Zhuang Liu Lab-style reporting (`references/05-zlab-writing-guide.md`, from `zlab-princeton-internal/writing-guide`)** for all chat replies, daily reports, weekly digests, and Markdown notes (write for the reader with zero unexplained jargon `G.1`, 2–3 sentence bottom-line summary `G.2`, one main point per short paragraph `S.1`, tie numbers directly to conclusions `G.4`, never overclaim `G.5`, show failure cases & limitations `S.6–S.7`, 1-decimal percentages `F.6`, zero hype words `L.2` or AI clichés `L.6`, avoid em-dashes `F.2`, sparse bold `F.3`, 100% raw-file accuracy), task framing, **prompt optimization / Task Brief writing**, moderating 4-thinker battles, maintaining `RESEARCH_STATE.md` + `research/*.md`, signing off final diffs, and running Git checkpoints.
- **`Neon-XHigh` (`gemini-4-neon-xhigh`) + `Carbon` (`gemini-4-carbon-high`) + `Opus` (`claude-opus-5-5-high`) — Thinking Arena Specialists**:
  - Spawned via native `swarm` (`workspace:"inherit"`) **strictly for idea exploration, architectural trade-off debates, and plan locking** alongside **`Astra` (`gpt-6.3-astra`, `xhigh` non-fast)**:
    - `neon-xhigh` (`gemini-4-neon-xhigh`): systematic architectural depth & clean synthesis (complements `Carbon`'s divergent exploration).
    - `carbon` (`gemini-4-carbon-high`): bold, creative, divergent mechanisms.
    - `opus` (`claude-opus-5-5-high`): Anthropic frontier theoretical/structural critique — dedicated **exclusively** to ideation & plan locking (never routine coding/monitoring).
- **`Neon-High` (`gemini-4-neon-high`) Independent Code & Anti-Defensive Review + `Helium-XHigh` (`gemini-helium-xhigh`) Watchtower & Session-Continuity Gate**:
  - **Clean-code rule**: All substantive code writing, debugging, and refactoring goes to **`Astra` (`gpt-6.3-astra`, `high`, standard non-fast `service_tier="default"`)** via `codex_node.py --role code`. Every substantive diff MUST then be independently reviewed by **`Neon High` (`gemini-4-neon-high`)** using [scripts/neon-review.txt](./scripts/neon-review.txt) — checking correctness, regressions, data integrity, AND a dedicated **「无效防御性代码」** audit to strip redundant guards, unreachable branches, error-swallowing `try/except` blocks, fake-success fallbacks, and speculative wrappers/abstractions. Fixes go back to `Astra (high)` and `Neon High` re-verifies the revised diff.
  - **AGY Watchtower & Session-Continuity Gate (`Helium XHigh`, replacing `Hydrogen`)**: Use **`Terra`** as primary execution supervisor and **`Helium XHigh` (`gemini-helium-xhigh`)** for Antigravity-side watching/verification **AND** for judging **`RESUME` vs `FORK` vs `FRESH`** before dispatching `codex` CLI (`codex_node.py`) or `agy` CLI (`session_gate.py`) / Swarm workers whenever prior sessions exist:
    - **`RESUME`** (`codex_node.py resume <alias>`, `session_gate.py agy-exec --session <alias>`, or messaging existing `@worker` / subagent `conversationId`): Prior history preserves live code mental models, `@neon-review` diff-fix context, Round-2/3 debate positions, or active traceback context that improves task execution.
    - **`FORK`** (`codex_node.py fork <alias>` or `swarm{action:"add", ..., fork:"<member>"}`): Shared context helps, **but** branching an alternative path avoids polluting or anchoring the parent session.
    - **`FRESH`** (`codex_node.py run`, fresh `session_gate.py agy-exec --name <alias>`, or fresh `swarm add`): Prior history would induce **cognitive inertia / confirmation bias** — **mandatory `FRESH`** for all cold read-only audits (`codex_node.py audit`), Clean Reimplements after 2 failed debug patches, bloated threads (`> 6–8` turns with changed framing), Round-1 independent ideation, or switching to a new phase/module (pass clean disk truth via `RESEARCH_STATE.md` / `--context-file` instead).
  - **Explicit authorization**: When running a **Neon-XHigh × Carbon × Opus × Astra (`xhigh`) Thinking Battle**, **Astra (`high`) × Neon-High Cross-Review**, or **`Helium-XHigh` Watchtower / Session Gate**, **explicitly use Antigravity's native `swarm` tool** to pin exact model IDs:
    1. First call `swarm{action:"models", all:true}` to inspect exact available model names and live quota (`gemini-4-neon-xhigh`, `gemini-4-carbon-high`, `claude-opus-5-5-high`, `gemini-4-neon-high`, `gemini-helium-xhigh`).
    2. Name the session once: `swarm{action:"title", title:"StarForge: <short goal>"}`.
    3. Spawn ONLY the worker(s) needed for the current phase:
       - **Neon-XHigh (Thinker — Ideation & Periodic Reviews ONLY)**:
         ```text
         swarm{action:"add", name:"neon-xhigh", model:"gemini-4-neon-xhigh", workspace:"inherit", brief:"..."}
         ```
       - **Opus (Thinker — Ideation & Periodic Reviews ONLY)**:
         ```text
         swarm{action:"add", name:"opus", model:"claude-opus-5-5-high", workspace:"inherit", brief:"..."}
         ```
       - **Carbon (Thinker)**:
         ```text
         swarm{action:"add", name:"carbon", model:"gemini-4-carbon-high", workspace:"inherit", brief:"..."}
         ```
       - **Neon-High (Gemini Cross-Family Code Reviewer / Parallel Coder)**:
         ```text
         swarm{action:"add", name:"neon-review", model:"gemini-4-neon-high", workspace:"inherit|share", brief:"..."}
         ```
       - **Helium-XHigh (AGY Watchtower & Session-Continuity Gate, replacing Hydrogen)**:
         ```text
         swarm{action:"add", name:"helium", model:"gemini-helium-xhigh", workspace:"inherit", brief:"..."}
         ```
    4. Remember `swarm` board rules:
       - `post_message`, `read_board`, and `swarm_wait` become available on the turn *after* the first `swarm add` — so put the full first assignment (pointing to local `RESEARCH_STATE.md` / `research/*.md`) in `brief`, launch the Codex counterpart (`Astra`) in parallel on the same turn, and instruct workers to reply `@coordinator [done] ...`.
       - Keep spawned workers alive (`waiting` costs zero tokens!) across multi-round battles or code-fix loops rather than killing and re-adding, consulting `@helium` (`gemini-helium-xhigh`) whenever deciding whether an existing worker/thread should be `RESUME`d, `FORK`ed, or started `FRESH`. Only `kill` when the entire project milestone ends (and land any `workspace:"share"` commits first!).
       - If a worker hits quota exhaustion, switch via `swarm{action:"model", name, model}` and inform the user.
       - On small/quick tasks where spinning up a full swarm is overkill, `Carbon High` handles orchestration directly (or invokes `session_gate.py decide` for CLI dispatches) without unnecessary overhead.

### B. GPT / Codex Family (Local Codex CLI via `codex_node.py`)
Every Codex node runs via `scripts/codex_node.py` with full local permissions (`--dangerously-bypass-approvals-and-sandbox`), EXCEPT cold audits which use `audit` (`--sandbox read-only`, **mandatory `FRESH`**):

| Role (`--role`) | Model (`env` override) | Default Effort & Tier | Escalation / Override Policy |
| :--- | :--- | :--- | :--- |
| **`Astra`** (`think` / `audit`) | `gpt-6.3-astra` (`CODEX_COLLAB_MODEL_THINK`) | **`xhigh`**, **strictly non-fast `service_tier="default"`** | **4-Expert Council reviews (`09:00` & `20:00 BJT`), major battles, and scheduled zero-context `read-only` cold audits (`audit`)**: **`xhigh`**, strictly non-fast (`service_tier="default"` — NEVER use `ultra` and NEVER enable Fast on `Astra`). Can optionally pass `--effort high` for quick spot checks. |
| **`Astra`** (`code`) | `gpt-6.3-astra` (`CODEX_COLLAB_MODEL_CODE`) | **`high`**, **standard non-fast `service_tier="default"`** | Default **`high` + `default` (NEVER Fast)** for all implementation, refactoring, debugging, profiling, and review fixes; **every substantive change MUST be independently reviewed by Gemini `Neon High` (`scripts/neon-review.txt`) with a dedicated 「无效防御性代码」 check** before committing or launching GPU jobs. |
| **`Terra`** (`exec`) | `gpt-6.1-terra` (`CODEX_COLLAB_MODEL_EXEC`) | `medium`, **Fast `service_tier="priority"`** | `low`: quick checks, status, metric extraction.<br>`medium`: sanity runs, test suites, single-run monitoring.<br>`high`+: multi-seed queues, OOM/NaN recovery loops. |

---

## 2. Entry Router: Start Every Substantive Session Here

### Step 0: Cold-Start Recovery (`Carbon High` First!)
1. Check for `RESEARCH_STATE.md`, `research/state.json`, or legacy `refine-logs/` in the workspace.
   - If found: read `RESEARCH_STATE.md` + `research_state.py phase-status` first; resume forward instead of restarting.
   - If starting fresh: run `research_state.py init <project_dir>` (non-destructive) to scaffold Markdown memory + safe `.gitignore`.
2. Check `git status -sb` and `session_gate.py candidates` so you respect any existing uncommitted work and tracked `codex` / `agy` sessions.

### Step 1: Pick the Track & Active Model Pairing

| User Request Shape | Track & Active Pairing | Load Reference(s) |
| :--- | :--- | :--- |
| **"Explore direction / find ideas / design method / check novelty"** | **Track A — 4-Thinker Multi-Round Thinking Arena**: `Carbon High` grounds & frames → **Default 3-Round All-vs-All Battle** (`Neon-XHigh` × `Carbon` × `Opus 5.5` × `Astra xhigh`: R1 independent `FRESH` → R2 each critiques the other 3 & revises own plan via `RESUME` → R3 final convergence via `RESUME`) → `Astra` cold novelty check (`FRESH`) → `Carbon High` writes `PROPOSAL.md` + `EXPERIMENT_PLAN.md` + Git checkpoint | `01-ideation-and-battle.md`, `04-workspace-git-and-memory.md` |
| **"Implement idea / build feature / refactor / debug"** | **Track B — Coding Forge (GPT-Astra `high` Non-Fast × Neon-High Anti-Defensive Review + Helium-XHigh Session Gate)**: `Carbon High` freezes `ASSUMPTIONS.md` & optimizes Task Brief → **`Helium XHigh` judges `RESUME` vs `FORK` vs `FRESH`** → **`Astra` (`high`, non-fast `default`) primary coding/debug** + mandatory **`Neon High` (`gemini-4-neon-high`)** independent diff review (`scripts/neon-review.txt`, including standalone **无效防御性代码** check) → fixes `RESUME` `Astra (high)` & `Neon High` re-checks revised diff (forcing `FRESH` if >2 patches fail) → `Astra (high/xhigh, non-fast)` cold Silent-Assumption Sweep (`FRESH`) → `Carbon High` verifies & checkpoints Git | `02-coding-forge-and-experiments.md`, `03-review-audit-and-gates.md`, `04-workspace-git-and-memory.md` |
| **"Run experiments / monitor GPU / complete ablations / verify claims"** | **Track C — Watchtower, Mandatory Post-Experiment Codex Anti-Optimism Verification, Periodic Cold-Audit & Evidence Gate**: **`Terra`** (and **`Helium-XHigh`** inside AGY) supervises runs (`Astra high non-fast` auto-debug if crashed, verified by `Neon High`) → **Mandatory Post-Experiment Codex CLI Verification Gate (AFTER EVERY completed experiment result, BEFORE Gemini reports conclusions!)**: run `codex_node.py audit --effort xhigh --service-tier default --ephemeral` (mandatory `FRESH`, raw paths ONLY) to verify numbers, confounds, and failure cases against Gemini optimism bias; for multi-wave diagnostic follow-ups (`codex_node.py --role think`), keep **`Helium XHigh` (`session_gate.py decide`)** governing `RESUME` vs `FORK` vs `FRESH` → **Scheduled Daily Cold Audit (`19:30 BJT`)** + **Twice-Daily Council Reviews** → `check-evidence` pre-check + Result-to-Claim → **`Carbon High`** reports in **Zhuang Liu Lab style (`05-zlab-writing-guide.md`)**, updates `EXPERIMENT_INDEX.md` / `FINDINGS.md` + Git checkpoint | `02-coding-forge-and-experiments.md`, `03-review-audit-and-gates.md`, `04-workspace-git-and-memory.md`, `05-zlab-writing-guide.md` |
| **"Audit / iteratively polish an existing codebase or research repo"** | **Track D — Multi-Round Review Loop**: `Astra` (`hard`/`nightmare`) + `Neon-High` review (`scripts/neon-review.txt`) → `Astra (high)` fix (`Helium XHigh` gates `RESUME` vs `FRESH`) → `Neon-High` re-checks revised diff → `Terra` / `Helium-XHigh` verifies → `Carbon High` logs `REVIEWS.md` & checkpoints Git | `03-review-audit-and-gates.md`, `04-workspace-git-and-memory.md` |
| **"Resume / review history / craft better prompts / avoid repeating ideas"** | **Track E — `Carbon High` Synthesis & Prompt Craft**: `Carbon High` reads `RESEARCH_STATE.md` + `EXPERIMENT_INDEX.md` + `FINDINGS.md`, consults `Helium XHigh` (`session_gate.py`) on session reuse vs fresh start, refines prompts/briefs, and queues the next approved step | `04-workspace-git-and-memory.md` |

---

## 3. Quick Command Reference

```bash
CODEX_NODE=~/.gemini/config/plugins/codex-collab/skills/starforge/scripts/codex_node.py
SESSION_GATE=~/.gemini/config/plugins/codex-collab/skills/starforge/scripts/session_gate.py
STATE_TOOL=~/.gemini/config/plugins/codex-collab/skills/starforge/scripts/research_state.py
LIT_TOOL=~/.gemini/config/plugins/codex-collab/skills/starforge/scripts/lit_fetch.py

# Inspect tracked Codex & AGY CLI sessions + Helium XHigh RESUME/FORK/FRESH adjudication
python3 "$SESSION_GATE" candidates --cwd /path/to/project
python3 "$SESSION_GATE" decide --backend codex --role code --cwd /path/to/project \
  --task "Address Neon High review findings on Rung F2 diff"
python3 "$SESSION_GATE" decide --backend agy --role review --cwd /path/to/project \
  --task "Re-verify revised Rung F2 diff against scripts/neon-review.txt"

# Stateful AGY CLI turn (persists alias -> conversation_id; passes --resume automatically when --session is set)
python3 "$SESSION_GATE" agy-exec --name neon-f2 --model gemini-4-neon-high --effort high \
  --cwd /path/to/project --prompt-file /tmp/review_brief.md
python3 "$SESSION_GATE" agy-exec --session neon-f2 --cwd /path/to/project \
  --prompt "Re-check the updated diff after Astra's fix."

# Astra (think) — debate / critique (defaults to xhigh, non-fast service_tier="default")
python3 "$CODEX_NODE" run --role think --name battle-01 \
  --cwd /path/to/project --context-file RESEARCH_STATE.md --context-file research/PROPOSAL.md <<'EOF'
...
EOF

# Astra (code) — implement / debug / fix (defaults to gpt-6.3-astra, high, non-fast service_tier="default")
# Follow Helium XHigh's ruling: `run` for FRESH rungs/reimplements, `resume <alias>` for iterative review fixes!
python3 "$CODEX_NODE" run --role code --name forge-f1 \
  --cwd /path/to/project --context-file RESEARCH_STATE.md --context-file research/ASSUMPTIONS.md <<'EOF'
...
EOF
python3 "$CODEX_NODE" resume forge-f1 --cwd /path/to/project --prompt-file /tmp/fix_brief.md

# Terra (exec) — supervised training / eval / monitoring
python3 "$CODEX_NODE" run --role exec --effort medium --name watch-m1 \
  --cwd /path/to/project --context-file RESEARCH_STATE.md --context-file research/EXPERIMENT_PLAN.md <<'EOF'
...
EOF

# Astra cold read-only audit (ALWAYS FRESH, paths only, no executor summary)
python3 "$CODEX_NODE" audit --effort xhigh --cwd /path/to/project \
  --file scripts/eval.py --file outputs/metrics.json --file research/EXPERIMENT_INDEX.md <<'EOF'
Run Experiment Integrity Audit A-F. Report PASS/WARN/FAIL with file:line evidence.
EOF
```

---

## 4. Non-Negotiable End-of-Milestone Hygiene (`Carbon High`'s Sign-Off)

Before handing back to the user at any milestone:
1. **Verify directly**: Inspect `git diff`, test outputs, and raw metric files yourself.
2. **Persist clean Markdown**: Update `RESEARCH_STATE.md` and `research/*.md` (readable, structured, human-toned, exact raw paths & active thread aliases).
3. **Checkpoint Git safely**: Commit verified changes via `research_state.py checkpoint` (blocking accidental weights/binaries/`>5MB` dumps).
4. **Stay Markdown-first**: Never generate unsolicited LaTeX papers, PDFs, or presentation graphics.
