# StarForge — Tri-Family Research & Engineering Plugin

**Gemini (`Neon` · `Carbon` · `Helium XHigh`) × Claude (`Opus 5.5`) × GPT/Codex (`Astra` · `Terra`)**

A compact, self-contained, zero-dependency Antigravity plugin & skill (`starforge`) uniting **Gemini**, **Claude Opus 5.5**, and **Codex/GPT** with ARIS's long-horizon scientific discipline — all recorded in clean **Markdown** with Helium-gated session continuity, safe Git checkpointing, executive-brief digests, and scheduled independent cold audits.

## Tri-Family Division of Labor & Quota-Optimal Routing

| Role | Model(s) | Effort & Tier | Superpower |
| :--- | :--- | :--- | :--- |
| **Conductor, Chronicler & Prompt Architect** | **Gemini `Carbon`** (`gemini-4-carbon-high`) | `High` (main chat) | Global orchestration, prompt crafting, moderating 4-thinker debates, Markdown docs, final sign-off, Git checkpoints, and plain-language jargon-free executive digests |
| **Thinking Arena (4-Thinker Tri-Family Council)** | **`Neon-XHigh`** × **`Carbon`** × **`Opus 5.5`** × **`Astra`** (`gpt-6.3-astra`) | `Opus`/`Carbon`/`Neon-XHigh` + `Astra` **`xhigh` non-fast (`service_tier="default"`)** | 3-round all-vs-all ideation, twice-daily periodic result reviews (`09:00` / `20:00` before digests), and scheduled zero-context `read-only` cold audits of Gemini-led tasks (NEVER `ultra`, NEVER Fast on `Astra`) |
| **Coding Forge (GPT-Astra `high` Non-Fast × Neon High Anti-Defensive Review)** | **GPT `Astra`** (`gpt-6.3-astra`) × **Gemini `Neon`** (`gemini-4-neon-high`) | `Astra` **`high` non-fast (`default`)** × `Neon` `High` | `Astra high` primary coding/debugging/refactoring + mandatory **`Neon High`** independent diff verification with dedicated **「无效防御性代码」** check (`scripts/neon-review.txt`) |
| **Watchtower & Session-Continuity Gate** | **GPT `Terra`** (`gpt-6.1-terra`) + **Gemini `Helium XHigh`** (`gemini-helium-xhigh`) | `Terra` Fast `priority` (`Low`/`Med`/`High`) + **`Helium XHigh`** | `Terra` supervises training/eval queues, GPU/VRAM/NaN checks, raw metric collection; **`Helium XHigh`** replaces `Hydrogen` for AGY-side watching **AND** gates `codex` CLI / `agy` CLI session reuse (`RESUME` vs `FORK` vs `FRESH`, balancing context gain against cognitive inertia) |

## Key Updates (v2.7.0)

- **Mandatory Post-Experiment Codex CLI Anti-Optimism Verification Gate (Preserving `Helium XHigh` Session Continuity)**: After every completed experiment result and before Gemini reports conclusions or passes a gate, StarForge invokes `codex` CLI (`Astra 6.3`, non-fast `service_tier="default"`) to verify raw JSON/JSONL receipts, sample sizes, confounds, and failure modes — curbing Gemini's optimism bias. Raw-receipt audits run strictly `FRESH` (`codex_node.py audit --ephemeral`, read-only), while ongoing multi-wave diagnostic/critique threads continue to route through the **`Helium XHigh` Session-Continuity Gate (`session_gate.py decide`)** deciding `RESUME` vs `FORK` vs `FRESH`.
- **Zhuang Liu Lab Writing & Reporting Guide Integrated (`references/05-zlab-writing-guide.md`)**: Bundled [zlab-princeton-internal/writing-guide](https://github.com/zlab-princeton-internal/writing-guide) directly into StarForge and enforced across all chat explanations, daily reports, weekly digests, and Markdown notes (write for the reader, 2–3 sentence core takeaway first, one main point per short paragraph, spell out acronyms on first use, show failure cases & limitations, 1-decimal percentages, zero hype/AI clichés, avoid em-dashes, sparse bold).
- **`Helium XHigh` (`gemini-helium-xhigh`) Watchtower & Session-Continuity Gate (`scripts/session_gate.py`)**: Replaced `Hydrogen` across all AGY-side supervision duties with **`Gemini Helium` (`XHigh`, `gemini-helium-xhigh`)**, and added a pre-dispatch **Session-Continuity Gate** (`@helium` on `swarm` or `session_gate.py decide` + stateful `session_gate.py agy-exec`) so `codex` CLI and `agy` CLI no longer blindly open fresh conversations on every call (losing valuable multi-turn context) nor blindly resume stale threads when history creates cognitive inertia / confirmation bias.
- **Carbon High Main Conductor & Plain-Language Reporting**: Main conversation conductor, chronicler, and prompt architect runs on **`Gemini Carbon` (`High`, `gemini-4-carbon-high`)**, enforcing plain, jargon-free everyday Chinese reporting while keeping **`Neon High` (`gemini-4-neon-high`)** as the dedicated independent anti-defensive code reviewer (`scripts/neon-review.txt`) for `Astra 6.3 high`.
- **Astra-6.3-High Coder × Neon High Anti-Defensive Review**: `code` role defaults to **`gpt-6.3-astra` (`high`, standard non-fast `service_tier="default"`)**, paired with mandatory **`Neon High`** independent diff review (`scripts/neon-review.txt`) featuring a dedicated **「无效防御性代码」** checklist.
- **Tri-Family Frontier Routing (`codex_node.py --service-tier`)**: `Astra` defaults to **`xhigh` + `default` (strictly non-fast)** for 4-expert councils, battles, and cold audits, and **`high` + `default` (non-fast)** for coding/debugging; `Terra` defaults to `medium` + `priority` (Fast) for supervision.
- **Scheduled Zero-Context Cold Audit & Twice-Daily Councils**: Daily `Astra (xhigh, non-fast, read-only, mandatory FRESH)` cold audit + twice-daily 4-expert reviews before Morning (`09:00 BJT`) and Evening (`20:00 BJT`) briefings.

## Layout

```text
codex-collab/ (shareable as starforge/)
├── plugin.json
├── README.md
├── assets/logo.svg
├── rules/AGENTS.md
├── tests/
│   └── test_session_gate.py
└── skills/starforge/
    ├── SKILL.md
    ├── references/
    │   ├── 01-ideation-and-battle.md
    │   ├── 02-coding-forge-and-experiments.md
    │   ├── 03-review-audit-and-gates.md
    │   ├── 04-workspace-git-and-memory.md
    │   └── 05-zlab-writing-guide.md
    └── scripts/
        ├── codex_node.py
        ├── session_gate.py
        ├── neon-review.txt
        ├── research_state.py
        └── lit_fetch.py
```

## Installation & Sharing

- **Global Plugin (Recommended)**: Copy this folder to `~/.gemini/config/plugins/starforge/` (or keep under `~/.gemini/config/plugins/codex-collab/`). Requires local authenticated `codex` & `agy` CLIs and Python 3.8+.
- **Standalone Skill**: Copy `skills/starforge/` into `<project>/.agents/skills/starforge/` or `~/.gemini/config/skills/starforge/`.
- **Custom Model Overrides**: `CODEX_COLLAB_MODEL_THINK`, `CODEX_COLLAB_MODEL_CODE`, `CODEX_COLLAB_MODEL_EXEC`, `STARFORGE_GATE_MODEL`, `CODEX_BIN`, `AGY_BIN`.
