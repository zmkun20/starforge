# Module 04 — `Carbon High` Chronicler Protocol: Markdown Memory, Prompt Craft, Workspace Hygiene & Safe Git

**`Carbon` (`High`, `gemini-4-carbon-high`)** is StarForge's main conductor, chief chronicler, plain-language reporter, prompt engineer, and workspace steward. Clear, human-readable Markdown records + sharp prompts + Helium-gated session continuity + disciplined Git commits are what let all models (`Carbon`, `Neon`, `Helium XHigh`, `Opus 5.5`, `Astra`, `Terra`) work together seamlessly across days and conversations.

---

## 1. Standard Disk-First Workspace Layout

Run `research_state.py init <project_dir>` for new workspaces (non-destructive). If a repo already has `refine-logs/` or `docs/`, link and adopt those existing paths inside `RESEARCH_STATE.md` rather than duplicating them.

```text
<project-root>/
├── RESEARCH_STATE.md          # ★ SINGLE COLD-START ENTRY POINT (<150 lines, owned by Carbon High)
├── research/
│   ├── LITERATURE.md          # Verified papers, taxonomy, field gaps (G1, G2, ...)
│   ├── IDEAS.md               # Candidate ideas, Carbon-Astra verdicts, anti-repeat archive
│   ├── PROPOSAL.md            # Immutable Problem Anchor + Method Thesis + Complexity Budget
│   ├── ASSUMPTIONS.md         # Interface & Semantic Assumption Ledger (declared BEFORE code)
│   ├── EXPERIMENT_PLAN.md     # Claim Map -> Experiment Blocks -> Milestones (M0..M3)
│   ├── EXPERIMENT_INDEX.md    # Compact comparable table of all runs (derived index)
│   ├── FINDINGS.md            # Chronological insights, negative results, postmortems, decisions
│   ├── REVIEWS.md             # 4-Thinker battles, Astra-Neon code reviews, Astra audits
│   └── state.json             # Resumable phase state machine (`done` vs `accepted`)
├── src/ (or existing code)
├── scripts/                   # Clean, parameterized launch/eval/utility scripts
├── tests/                     # Fast sanity & regression tests
├── scratch/                   # Gitignored temporary probe scripts (keep root clean!)
└── outputs/                   # Gitignored heavy logs, checkpoints, raw media dumps
```

---

## 2. `Carbon High`'s Prompt-Craft & Task-Brief Standards

One of `Carbon High`'s highest-leverage jobs is writing **tailored prompts** that play to each model's strengths and restrain its blind spots:

| Target Model | How `Carbon High` Tunes the Prompt |
| :--- | :--- |
| **`Carbon` (Gemini High)** | Encourage bold reframings, minimal-vs-frontier leaps, and conceptual elegance — **plus** require an explicit falsification test and complexity cap so ideas stay grounded. |
| **`Astra` (GPT-6.3-Astra)** | Demand concrete `file:line` evidence, calibrated verdict limits, and **steelman-before-attack** on `Carbon`'s best ideas so skepticism stays constructive rather than reflexively defensive. |
| **`Neon High` (Gemini Reviewer)** | Provide clear architectural boundaries, clean interface contracts, and run `scripts/neon-review.txt` on `Astra (high)`'s actual diff — explicitly auditing correctness AND 「无效防御性代码」. |
| **`Helium XHigh` (`gemini-helium-xhigh`, AGY Watchtower & Session Gate)** | Replaces `Hydrogen` for all Antigravity-side polling, log/metric checks, and status verification **AND** makes pre-dispatch **`RESUME` vs `FORK` vs `FRESH`** rulings for `codex` CLI & `agy` CLI (`session_gate.py decide` or `@helium` on `swarm`) — explicitly weighing **Historical Context Gain** (retaining code mental models, diff/debate history, and traceback context) against **Cognitive Inertia Risk** (confirmation bias, tunnel vision after failed patches, bloated history, or contaminated zero-context audits). |
| **`Astra` (`code`, `gpt-6.3-astra` `high`, `default`)** | Write dense, unambiguous engineering briefs: **Goal, Exact Files/Scope, Conda/Env, Constraints (do not touch X, avoid unnecessary defensive boilerplate/fallback wrappers), Exact Acceptance Command** — plus `--context-file` paths to local truth. |
| **`Terra` (GPT-6.1-terra)** | Give exact launch commands, GPU/VRAM/NaN watch thresholds, expected output JSON paths, and explicit failure-stop rules so runs never hang silently. |

---

## 3. `RESEARCH_STATE.md` & Comparable `EXPERIMENT_INDEX.md` Rules

Keep `RESEARCH_STATE.md` under **150 lines**, human-readable, and updated at every milestone boundary (Problem Anchor, Current Phase, Active Threads/Jobs, Headline Verified Results with raw paths, Confirmed & Rejected Decisions, Next Concrete Action).

In `research/EXPERIMENT_INDEX.md`, enforce strict scientific comparability:
1. **Separate Execution from Conclusion**: Always tag maturity (`SMOKE` | `MID` | `DEV` | `FINAL`). Training finished ≠ eval finished ≠ claim supported.
2. **Preserve Unknowns**: Leave unmeasured/in-progress cells as `PENDING` or `N/A` — **never `0`**.
3. **Separate Lineage**: Distinguish design inspiration from weight initialization (`parent_ckpt: scratch` vs `outputs/r001/best.pt`).
4. **Apples-to-Apples Parity**: Group comparisons strictly by matching task, split, metric definition, unit, and stopping rule; put cost/latency alongside accuracy.
5. **Trace Every Number**: Link every metric row directly to its raw file path (`outputs/.../metrics.json`) and audit status.
6. **Capture Hygiene (Anti-Self-Poisoning)**:
   - **DO log** negative scientific results and disproved hypotheses in `research/FINDINGS.md` and `research/IDEAS.md` (prevents repeat dead ends).
   - **DO NOT log** transient operational failures (*"network dropped"*, *"GPU busy"*) as permanent scientific findings — record the concrete fix/config instead.

---

## 4. Multi-Agent Cold-Start Handoff Table

Every model reads local disk truth rather than stale chat paraphrases:

| Model / Role | Local Files Passed Directly |
| :--- | :--- |
| **`Carbon`** (`swarm`) | `RESEARCH_STATE.md`, `research/LITERATURE.md`, `research/IDEAS.md`, `research/PROPOSAL.md` |
| **`Astra`** (`think`) | `--context-file RESEARCH_STATE.md --context-file research/PROPOSAL.md` (or `LITERATURE.md`) |
| **`Neon High`** (`swarm` reviewer) | `RESEARCH_STATE.md`, `research/PROPOSAL.md`, `research/ASSUMPTIONS.md`, target `src/` or `git diff` |
| **`Helium XHigh`** (`swarm` watchtower & session gate) | `RESEARCH_STATE.md`, candidate session metadata (`session_gate.py candidates`), target log/metric paths |
| **`Astra` (`code`, `high`)** | `--context-file RESEARCH_STATE.md --context-file research/PROPOSAL.md --context-file research/ASSUMPTIONS.md` |
| **`Terra`** (`exec`) | `--context-file RESEARCH_STATE.md --context-file research/EXPERIMENT_PLAN.md --context-file research/EXPERIMENT_INDEX.md` |
| **`Astra` Cold Audit** (`audit`) | **Raw paths ONLY** via `--file` (eval scripts, raw metrics JSONs, configs, `EXPERIMENT_INDEX.md`) — **ZERO executor spin** |

---

## 5. Workspace Organization & Safe Git Checkpointing

- **Clean root**: Never scatter throwaway files (`tmp.py`, `test_v2.py`, ad-hoc logs) in project root. Temporary probes go in `scratch/` (gitignored) and get deleted; reusable scripts live in `scripts/`.
- **Timely Git Milestones**: Commit cleanly at every verified boundary using `research_state.py checkpoint`:
  - `research(init): bootstrap workspace, problem anchor, and gitignore`
  - `research(plan): record Carbon-Astra proposal, assumptions, and experiment plan`
  - `feat(spine): F0 runnable skeleton verified` / `feat(<mod>): Fi verified after Astra-Neon review`
  - `fix(<mod>): <concise root cause>`
  - `exp(<run_id>): log verified metrics, evidence check, and findings`
  - `review(round-N): address cross-family audit findings`
- **Built-in Safety Guards**: `research_state.py checkpoint` refuses files `> 5MB` or weight/archive/media extensions (`.pt`, `.pth`, `.ckpt`, `.safetensors`, `.bin`, `.h5`, `.npy`, `.npz`, `.parquet`, `.tar`, `.gz`, `.zip`, `.mp4`), stages only clean scoped files, and never runs `git push --force`, `git reset --hard`, or `git commit --amend` unasked.

---

## 6. Chat Updates, Daily Reports & Weekly Digests (`references/05-zlab-writing-guide.md`)

All user-facing chat explanations, daily morning/evening briefings, weekly digests, and Markdown summaries MUST follow **`references/05-zlab-writing-guide.md`** (adapted from [zlab-princeton-internal/writing-guide](https://github.com/zlab-princeton-internal/writing-guide)):
1. **Verify first via Codex CLI (`Module 03`)**: Never publish unverified or optimistically spun experiment numbers; incorporate Codex's post-experiment caveats and failure modes directly.
2. **Clarity & structure (`G.1`, `G.2`, `S.1`, `G.4`)**: Open with a 2–3 sentence core takeaway, write for the reader with zero unexplained jargon, spell out acronyms on first use (`L.9`), keep one main point per short paragraph, and tie every reported number to the decision or hypothesis.
3. **Restraint & honesty (`G.5`, `S.6`, `S.7`, `L.1`, `L.2`, `L.4`, `L.6`, `F.2`, `F.3`, `F.6`)**: Report failure cases, sample-size limits, and unfinished checks plainly; use 1-decimal percentage precision (`34.4%`); cut filler words; ban hype/self-praise words (`novel`/`great`/`critical`/`重大突破`/`坐实`/`彻底`) and AI clichés; avoid em-dashes (`——`/`---`); use bold sparingly (never bold full sentences).
