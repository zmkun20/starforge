# Module 01 — Verified Survey & the 4-Thinker (`Neon-XHigh` × `Carbon` × `Opus 5.5` × `Astra xhigh+`) Thinking Battle

Use this module for **Track A**: direction exploration, idea generation, calibrated novelty checking, and method refinement — led by **`Carbon (High)` (Conductor)** moderating a live Tri-Family 4-Thinker council:
- **`Neon-XHigh`** (`gemini-4-neon-xhigh`): Systematic architectural depth, mathematical clarity, and base-model elegance.
- **`Carbon`** (`gemini-4-carbon-high`): Expansive, divergent, bold mechanisms and conceptual reframing.
- **`Opus 5.5`** (`claude-opus-5-5-high`, **ideation & plan locking ONLY**): Frontier Anthropic structural/statistical critique and clean experimental design (never wasted on routine coding or monitoring).
- **`Astra`** (`gpt-6.3-astra`, **strictly `xhigh` → `ultra` minimum**): Brutal rigor, code-grounded feasibility stress-tests, novelty check, and cold `read-only` audits.

---

## Phase 0: Grounding & Problem Anchor (`Carbon High`)

1. Read `RESEARCH_STATE.md`, `research/IDEAS.md`, and `research/FINDINGS.md` so you never repeat previously falsified mechanisms.
2. If the user provided a reference paper or base repo, inspect it directly and log its exact bottleneck, baseline metrics, and reusable code entry points.
3. Freeze an immutable **Problem Anchor** in `RESEARCH_STATE.md` and `research/PROPOSAL.md`:
   - **Bottom-line problem** · **Must-solve bottleneck** · **Non-goals** · **Constraints** (GPU/time/codebase) · **Success condition**.

---

## Phase 1: Verified Literature Survey (`Carbon High`)

Never cite a paper title, author, venue, year, or arXiv ID from memory.

1. Run `lit_fetch.py` (`arxiv`, `openalex`, `s2`) across at least 3 query formulations. If local network/TLS blocks external API calls, fall back immediately to Antigravity's built-in `search_web` to verify paper metadata.
2. Verify candidate papers (`lit_fetch.py verify` or direct web confirmation); tag anything unconfirmed as `[UNVERIFIED]`.
3. Write the landscape, representative verified works, and stable **Field Gap IDs** (`G1`, `G2`, ...) into `research/LITERATURE.md`.
4. Mark `survey` `done` via `research_state.py phase-set`.

---

## Phase 2: The 4-Thinker Multi-Round Cross-Verification Protocol (Default 3 Rounds!)

### Why Four Thinkers & Multiple Cross-Verification Rounds?
- **`Neon-XHigh`** (`gemini-4-neon-xhigh`): Systematic architectural depth, clean base-model simplicity, rigorous quantitative breakdowns.
- **`Carbon`** (`gemini-4-carbon-high`): Expansive, creative, divergent mechanisms and fresh scientific angles.
- **`Opus 5.5`** (`claude-opus-5-5-high`, **ideation, plan locking & periodic strategy reviews ONLY**): Frontier structural/statistical rigor, experimental design clarity, and mechanism-first framing.
- **`Astra`** (`gpt-6.3-astra`, **strictly `xhigh` → `ultra` minimum**): Brutal code-grounded skepticism, catching hidden confounds, prior-art overlap, and paper-claim gaps.
- **`Carbon` (`High`, Main Coordinator)**: Moderates the arena (and spawns a fresh-context `carbon` worker or contributes directly), packages cross-round summaries cleanly, decides whether 3 rounds suffice or 4+ rounds are needed, synthesizes the final **ADOPT / GATE / DROP** plan, and reports to the user in plain, jargon-free language.

### Standard 3-Round Protocol Before Launching Major Directions (Expandable to 4+ Rounds by `Carbon High`)

#### Round 1 — Independent Proposals (True Parallel, Zero Groupthink!)
1. `Carbon High` ensures `neon-xhigh`, `carbon`, and `opus` are spawned on the `swarm` board (`workspace:"inherit"`), and launches `Astra` (`codex_node.py run --role think --effort xhigh --name battle-<slug>`).
2. All 4 thinkers independently read `RESEARCH_STATE.md`, `research/GOAL.md`, `research/LITERATURE.md`, and relevant source/results, then post their independent proposals (never waiting on one another in Round 1).

#### Round 2 — All-vs-All Cross-Examination & Self-Revision (Mandatory!)
`Carbon High` packages **all four Round-1 proposals side-by-side** (concise structured digest + board seq refs) and sends the full 4-way bundle back to **every single thinker** (`post_message` to `@opus @neon-xhigh @carbon` + `codex_node.py resume battle-<slug>` to `Astra`):
- Every thinker MUST explicitly do three things:
  1. **Critique the other 3 proposals**: Name which specific ideas from the other 3 are strongest and MUST be absorbed, and which ideas have real methodological/compute flaws, duplicates, or weak ROI and should be cut or modified.
  2. **Revise their own Round-1 proposal**: Explicitly state what they are dropping, changing, or upgrading in their own proposal after seeing the other 3 thinkers' arguments (intellectual honesty over ego!).
  3. **Surface remaining genuine disagreements**: Flag any trade-off that still needs Round 3 resolution.

#### Round 3 — Final Convergence, Priority Lock & Kill-Criteria Sign-Off (Expand to Round 4+ if Major Clash Remains)
`Carbon High` synthesizes Round 2's cross-critiques into a concrete draft **ADOPT / GATE / DROP** plan with priority ordering, GPU budget, and falsification/stop-loss lines, and runs a final **Round 3** verification pass across all 4 thinkers:
- Each thinker gives a crisp **SIGN-OFF or FINAL OBJECTION** (only blocking if a fatal flaw, hidden confound, or missing control remains).
- If a genuine unresolved conflict persists, `Carbon High` runs an additional targeted Round 4 before locking — otherwise `Carbon High` locks the final plan, records the full 3-round evolution in `research/REVIEWS.md`, and presents the converged plan (in plain, jargon-free language) to the user!

---

## Phase 2.5: Periodic 4-Expert Result Review & Retrospective Cadence (Mandatory During Long-Horizon Campaigns!)

A research campaign MUST NOT go blind after Round 3 plan locking. The 4-Thinker Council (`Neon-XHigh × Carbon × Opus 5.5 × Astra xhigh+`) MUST be reconvened periodically to inspect fresh experimental evidence:
1. **Event-Driven Milestones**: Immediately after every major batch of results lands (e.g., completed 75k ablation batch, full Unseen500/Seen1000 eval, major diagnostic wave, or unexpected regression/anomaly).
2. **Time-Driven Cadence**: At least **every 24–48 hours** during active multi-day training/ablation waves, plus a deeper **Weekly Retrospective** (aligned with the Sunday Weekly Rollup).
3. **Structured 1–2 Round Review**:
   - `Carbon High` feeds the raw numbers, training curves, paired CIs, and failure cases to all 4 thinkers.
   - All 4 independently check for hidden confounds, convergence anomalies, negative results, and whether upcoming queued runs should be **kept, reprioritized, modified, or killed early** (with a Round-2 cross-check whenever the 4 experts disagree on the diagnosis or next move!).
   - Log every periodic review verdict in `research/REVIEWS.md` and highlight key takeaways in plain language in the user digest.

---

## Phase 3: Calibrated Novelty Check & `Carbon High` Synthesis
1. Run `Astra` (`codex_node.py audit --effort xhigh`) against `research/LITERATURE.md` + `research/IDEAS.md` with the verbatim **NOVELTY VERDICT LIMITS**:

```text
=== NOVELTY VERDICT LIMITS ===
Search/check exhaustively; judge calibrated. Two failures waste months equally:
passing an idea a published paper already contains, and killing a viable idea
because the territory has neighbors.
1. Proximity is information, not a verdict. Neighboring work belongs in the
   report; it is not by itself a reason to reject.
2. ABANDON has exactly one qualification: a specific verified published paper
   already contains this result — name that exact paper. No named paper, no ABANDON.
3. Crowded-but-deltaed is PROCEED: state the verifiable delta in one sentence.
   Thin or contested delta is PROCEED WITH CAUTION — state what evidence would
   make the delta carry. If you cannot name why the delta is thin, verdict is PROCEED.
4. Concurrent/competing work is not a veto — report it so the user decides.
5. Novelty can live in the combination, interaction, or empirical finding even if
   individual building blocks are known.
6. When torn between two verdicts at this early gate, choose the more permissive one.
Say plainly when an idea clears the check. Do not manufacture overlap.
```

2. **`Carbon High` Synthesizes & Documents**:
   - Write the converged plan into `research/PROPOSAL.md`:
     - Verbatim Problem Anchor · One-Sentence Method Thesis · Complexity Budget (reused vs new vs intentionally cut; prefer <= 2 new trainable pieces) · Concrete Module/Data-Flow/Loss/Inference Spec · Failure Modes & Cheap Diagnostics · 1–3 Minimal Claim-Driven Validation Blocks.
   - Log key points of the `Carbon` vs `Astra` battle (including any genuine unresolved structural trade-offs for the user to weigh in on — never fake consensus!) in `research/REVIEWS.md` and `research/IDEAS.md`.
   - Record acceptance (`research_state.py phase-accept`), update `RESEARCH_STATE.md`, and run `research_state.py checkpoint -m "research(plan): converge Carbon-Astra proposal"`.

> **Lightweight fallback**: For a tiny exploratory question where spinning up a swarm worker is unnecessary overhead, `Carbon High` writes the creative opening directly and debates `Astra` in 1–2 `think` turns.
