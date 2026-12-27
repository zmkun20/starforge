# Module 03 — Review Loops, Cold Experiment Integrity Audits, Result-to-Claim & Ablations

Use this module whenever judging quality, auditing experiment honesty, deciding what claims results support, or planning ablations (**Track C & Track D**).

---

## Core Invariant: Fan-Out / Execution ≠ Acceptance Jury

| Layer | Models | Allowed | Forbidden |
| :--- | :--- | :--- | :--- |
| **Execution / Fan-Out** | `Astra (code)`, `Terra`, `Helium-XHigh` (AGY watchtower & session gate), Antigravity `research` subagents | Propose candidates, write code, run experiments, collect raw logs, adjudicate `RESUME/FORK/FRESH` session reuse, mechanically deduplicate | Self-acquitting a phase as `accepted`, judging own experiment integrity |
| **Acceptance Jury** | Cold cross-family **`Astra`** (`gpt-6.3-astra`, `high`/`xhigh`, `read-only`), cross-family **`Astra (high)` ↔ `Neon High`** code peer-review (`neon-review.txt`), **OR** deterministic verifiers (`pytest`, `research_state.py check-evidence`) | Render novelty verdicts, review scores, integrity rulings (A–F), result-to-claim verdicts | Mutating the repo during an audit |

**`done` ≠ `accepted`**:
- `research_state.py phase-set ... done` marks execution complete.
- `research_state.py phase-accept ... --verdict-id <id> --reviewer <model_or_verifier>` is the ONLY path to `accepted` and automatically blocks same-family self-acquittal.

---

## 1. Multi-Round Auto-Review Loop (Track D)

Iterate `review → fix → verify → re-review` until accepted or `MAX_ROUNDS = 4`:

### Three Rigor Modes
- **`medium`**: Pass `RESEARCH_STATE.md` + key artifact paths to `Astra` (`think`, `xhigh`).
- **`hard` (default for active research)**: Cumulative **Reviewer Memory** (tracked in `research/REVIEWS.md`) + **Debate Protocol** (`Neon` / `Carbon` may rebut questionable findings with concrete file/metric evidence; `Astra` rules on the same thread).
- **`nightmare` (high-stakes milestone gate)**: Cold `codex_node.py audit --effort xhigh` (`read-only`) — `Astra` reads the repo directly with zero executor narrative and verifies code + raw results against every claim.

### Loop Execution
1. **Review**: `Astra` (`high` or `xhigh`, `read-only`) scores `1–10`, emits `Verdict ∈ {ready, almost, not ready}`, and lists `CRITICAL / MAJOR / MINOR` findings with `file:line`. (Optionally pair with `Neon High` on architecture/readability checks.)
2. **Stop Condition (BOTH must hold)**:
   - `Score >= 6/10` **AND** `Verdict ∈ {"ready", "almost"}` → call `phase-accept` and stop!
   - Never stop early on high score + `not ready`; never wrap this loop in a cron/timer!
3. **Fix & Verify**: `Carbon High` turns findings into crisp Task Briefs → `Helium XHigh` checks whether `Astra (high)` should `RESUME` the coding session or start `FRESH` (if stuck/bloated) → `Astra (high)` implements fixes → `Neon High` cross-checks the diff (`scripts/neon-review.txt`, including 「无效防御性代码」) → `Terra` (or `Helium-XHigh` inside AGY) re-runs verification tests → `Carbon High` logs the round in `research/REVIEWS.md` + `RESEARCH_STATE.md` and runs `research_state.py checkpoint -m "review(round-N): address Astra findings"`.
4. Resume the **same** `Astra` thread (`codex_node.py resume`) for the next round.

---

## 2. Mandatory Post-Experiment Codex CLI Anti-Optimism Verification Gate (Every Result!)

Gemini (`Carbon High`) naturally exhibits optimism bias when interpreting fresh numbers. Therefore, **after EVERY completed experiment result** (training + eval, ablation, benchmark run, or diagnostic probe) and **BEFORE** declaring a gate passed, updating headline claims, or writing a milestone/weekly report, StarForge **MUST** run a Codex CLI (`gpt-6.3-astra`, non-fast `service_tier="default"`) verification pass while preserving the **`Helium XHigh` Session-Continuity Gate (`RESUME` vs `FORK` vs `FRESH`)**:

### Routing Rule (Preserving `Helium XHigh` Session Continuity)
1. **Raw-Receipt & Anti-Overclaim Verification (Mandatory `FRESH`, Read-Only)**:
   - Run `session_gate.py decide --backend codex --role audit --cwd <project> --task "Verify completed run <run_id>"` (which deterministically enforces **`FRESH`** without loading prior history) and invoke:
     ```bash
     python3 "$CODEX_NODE" audit --effort xhigh --service-tier default --ephemeral \
       --cwd /path/to/project \
       --file outputs/<run>/summary.json --file outputs/<run>/episodes.jsonl \
       --file scripts/eval.py --file RESEARCH_STATE.md <<'EOF'
     Verify raw numbers, denominator/sample size, statistical significance, confounds, and failure modes. Flag any overclaim, missing receipt, or hidden bug with file:line evidence. Return PASS / WARN / FAIL.
     EOF
     ```
   - Pass **raw file paths ONLY** (`--file`) — **NEVER** inject Gemini's optimistic summary or interpretation!
2. **Multi-Wave Cross-Experiment Critique & Next-Step Diagnosis (`Helium XHigh` Gates `RESUME` vs `FORK` vs `FRESH`)**:
   - When comparing a new result against prior waves in an ongoing campaign or diagnosing *why* a run succeeded/failed (`codex_node.py --role think`), consult **`Helium XHigh` (`session_gate.py decide --backend codex --role think` or `@helium` on `swarm`)** before dispatching:
     - **`RESUME <alias>`**: Keeps Codex's existing skeptical mental model of earlier waves, configs, and failure patterns so cross-wave comparisons are sharper.
     - **`FORK <alias>`**: Branches a fresh hypothesis or alternative causal explanation without anchoring the parent verifier thread.
     - **`FRESH`**: Resets whenever history is bloated (`> 6–8` turns), framing shifted, or confirmation bias risk is high.
3. **Reporting Gate (`done` ≠ `accepted`)**:
   - Gemini may report raw execution completion only AFTER Codex's verification finishes, and MUST present Codex's exact caveats, sample-size limits, failure cases, and any `WARN`/`FAIL` findings plainly in **Zhuang Liu Lab style (`references/05-zlab-writing-guide.md`)**.
   - On `FAIL`: block gate progression and route fixes through `Astra (high)` + `Neon High` review before re-running.

---

## 3. Cold Experiment Integrity Audit (Anti-Fraud Checks A–F)

Run at every major milestone, daily `19:30 BJT` scheduled check, and **before** accepting headline metrics.

1. **`Carbon High` collects ONLY raw file paths** (eval scripts, result JSON/CSVs, configs, `research/EXPERIMENT_INDEX.md`, `research/FINDINGS.md`). **NEVER summarize, spin, or interpret the files for the auditor.**
2. Invoke `codex_node.py audit --effort xhigh --cwd <project> --file <p1> --file <p2> ...` (`gpt-6.3-astra`, `read-only`) with Checks **A–F**:
   - **A. Ground Truth Provenance**: Real dataset GT / official eval script vs model-derived pseudo-GT (`FAIL` if undeclared synthetic GT).
   - **B. Score Normalization Fraud**: Dividing by model's own max/min/mean or hiding raw scores (`FAIL` if prediction-statistic denominator masks true score).
   - **C. Result File Existence & Number Fidelity**: Every claimed number exists at the exact path, matches the metric key, and comes from a `DONE`/`FINAL` run (`FAIL` on missing files or mismatches).
   - **D. Dead Code Detection**: Metric functions defined in eval scripts are actually called and serialized (`WARN` if unused).
   - **E. Scope Honesty**: Wording ("comprehensive", "robust") matches actual tested scenes/datasets/splits/seeds (`WARN` if overstated).
   - **F. Evaluation Type Classification**: Label explicitly as `real_gt` | `synthetic_proxy` | `self_supervised_proxy` | `simulation_only` | `human_eval`.
3. `Carbon High` records the full `PASS | WARN | FAIL` verdict + `file:line` evidence in `research/REVIEWS.md`. On `FAIL`: block claim acceptance, fix eval code with `Astra (high)` + `Neon High` review, re-run with `Terra`, and re-audit.

---

## 4. Deterministic Evidence Pre-Check + Result-to-Claim Gate

### Step 1: Zero-LLM Deterministic Pre-Check
Write `research/claims_check.json` (`[{"id", "value", "source"}, ...]`) and run:
```bash
python3 "$STATE_TOOL" check-evidence /path/to/project --claims research/claims_check.json
```
Any `path_missing` or `value_not_found` item is **immediately rejected** (`claim_supported: no`, `evidence_not_found`) without wasting an `Astra` call.

### Step 2: Cross-Model Claim Ruling (`Astra` `xhigh`, `read-only`)
Pass ONLY claims that cleared Step 1 + raw deltas + baseline provenance + caveats + `research/EXPERIMENT_INDEX.md` to `codex_node.py audit --effort xhigh`. Require:
- `claim_supported`: `yes` | `partial` | `no`
- `what_results_support` / `what_results_dont_support` / `missing_evidence`
- `suggested_claim_revision` / `next_experiments_needed` / `confidence` (`high|medium|low`)

### Step 3: Route Based on Verdict (`Carbon High` Documents & Decides)
- **`no`**: Record a blunt postmortem + anti-repeat constraint in `research/FINDINGS.md`, checkpoint Git, and convene `Carbon` × `Astra` to pivot or rethink.
- **`partial`**: Narrow working claim to supported evidence, log gap in `research/FINDINGS.md`, queue targeted supplementary runs in `research/EXPERIMENT_PLAN.md`.
- **`yes`**: Record confirmed claim in `research/FINDINGS.md`, mark phase `accepted`, and trigger **Ablation Planning** if component attribution is incomplete.

---

## 5. Dual-Perspective Ablation Planner (`Astra` Leads + `Carbon` Diagnostics)

1. **`Astra` (`think`, `xhigh`) designs the core ablation list cold** from `PROPOSAL.md` + `EXPERIMENT_INDEX.md` (unfiltered by executor):
   - Priority: (1) Component removal/replacement → (2) Simpler design-choice comparisons → (3) Critical hyperparameter sensitivity.
   - Every ablation specifies `what_it_tests` and `expected_if_component_matters`. List **Unnecessary Ablations to Skip** explicitly.
2. *(Optional)* **`Carbon` (`High`)** suggests 1–2 creative diagnostic stress tests that reveal *why* the mechanism works or where it breaks.
3. **`Carbon` (`High`, Main Conductor)** checks compute budget, prioritizes **config-only ablations first**, schedules execution via `Astra (high)`/`Terra`, and records ALL ablation outcomes (including negative/no-op results!) in `research/EXPERIMENT_INDEX.md` and `research/FINDINGS.md`.
