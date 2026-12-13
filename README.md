# StarForge — Tri-Family Research & Engineering Plugin

**Gemini (`Neon` · `Carbon` · `Hydrogen`) × Claude (`Opus 5.5`) × GPT/Codex (`Astra` · `Sol` · `Terra`)**

A compact, self-contained, zero-dependency Antigravity plugin & skill (`starforge`) uniting **Gemini**, **Claude Opus 5.5**, and **Codex/GPT** with ARIS's long-horizon scientific discipline — all recorded in clean **Markdown** with safe Git checkpointing, executive-brief digests, and scheduled independent cold audits.

## Tri-Family Division of Labor & Quota-Optimal Routing

| Role | Model(s) | Effort & Tier | Superpower |
| :--- | :--- | :--- | :--- |
| **Conductor, Chronicler & Prompt Architect** | **Gemini `Neon`** | `High` (main chat) | Orchestration, prompt crafting, moderating 4-thinker debates, Markdown docs, diff sign-off, Git checkpoints, executive-brief digests |
| **Thinking Arena (4-Thinker Tri-Family Council)** | **`Neon-XHigh`** × **`Carbon`** × **`Opus 5.5`** × **`Astra`** (`gpt-6.3-astra`) | `Opus`/`Carbon`/`Neon-XHigh` + `Astra` **`ultra` non-fast (`service_tier="default"`)** | 3-round all-vs-all ideation, twice-daily periodic result reviews (`09:00` / `20:00` before digests), and scheduled zero-context `read-only` cold audits of Gemini-led tasks (NEVER Fast on `Astra`) |
| **Coding Forge (GPT-Sol `ultra` Fast × Neon High Cross-Verify)** | **GPT `Sol`** (`gpt-6.2-sol`) × **Gemini `Neon`** (`gemini-4-neon-high`) | `Sol` **`ultra` + Fast (`priority`)** × `Neon` `High` | `Sol` high-velocity frontier coding/debugging/refactoring + mandatory **`GPT × Neon High`** cross-family code & receipt verification |
| **Watchtower & Light Supervision** | **GPT `Terra`** (`gpt-6.1-terra`) + **Gemini `Hydrogen`** (`gemini-4-hydrogen-low`) | `Terra` Fast `priority` (`Low`/`Med`/`High`) + `Hydrogen Low` | `Terra` supervises training/eval queues, GPU/VRAM/NaN checks, raw metric collection; `Hydrogen Low` handles lightweight AGY-side watching |

## Key Updates (v2.3.0)

- **Tri-Family Frontier Routing (`codex_node.py --service-tier`)**: Explicit `service_tier` support (`default` non-fast vs `priority` Fast vs `flex`) — `Astra` defaults to **`ultra` + `default` (strictly non-fast)** for 4-expert councils, battles, and cold audits; `Sol` defaults to **`ultra` + `priority` (Fast)** with mandatory **`GPT × Neon High`** cross-family code verification; `Terra` defaults to `medium` + `priority` (Fast) for supervision.
- **Scheduled Zero-Context Cold Audit of Gemini-Led Tasks**: Built-in daily `Astra (ultra, non-fast, read-only)` audit verifying recent Git commits, reported metrics vs raw JSON receipts, cleanup hygiene, training resumes, and GPU quota compliance.
- **Twice-Daily Council & Executive-Brief Digest Discipline**: Structured 4-expert result reviews before Morning/Evening reports, crisp plain-language subordinate-to-leader digests (3–5 verified headline figures, zero internal codenames, no bloated tables).

## Layout

```text
codex-collab/ (shareable as starforge/)
├── plugin.json
├── README.md
├── assets/logo.svg
├── rules/AGENTS.md
└── skills/starforge/
    ├── SKILL.md
    ├── references/
    │   ├── 01-ideation-and-battle.md
    │   ├── 02-coding-forge-and-experiments.md
    │   ├── 03-review-audit-and-gates.md
    │   └── 04-workspace-git-and-memory.md
    └── scripts/
        ├── codex_node.py
        ├── research_state.py
        └── lit_fetch.py
```

## Installation & Sharing

- **Global Plugin (Recommended)**: Copy this folder to `~/.gemini/config/plugins/starforge/` (or keep under `~/.gemini/config/plugins/codex-collab/`). Requires local authenticated `codex` CLI and Python 3.8+.
- **Standalone Skill**: Copy `skills/starforge/` into `<project>/.agents/skills/starforge/` or `~/.gemini/config/skills/starforge/`.
- **Custom Model Overrides**: `CODEX_COLLAB_MODEL_THINK`, `CODEX_COLLAB_MODEL_CODE`, `CODEX_COLLAB_MODEL_EXEC`, `CODEX_BIN`.
