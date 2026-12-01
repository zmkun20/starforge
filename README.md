# StarForge — Dual-Family Research & Engineering Plugin

**Elements (`Neon` · `Carbon` · `Hydrogen`) × Cosmos (`Astra` · `Sol` · `Terra`)**

A compact, self-contained, zero-dependency Antigravity plugin & skill (`starforge`) uniting the full **Gemini family** and **Codex/GPT family** with ARIS's long-horizon scientific discipline — all recorded in clean **Markdown** with safe Git checkpointing.

## Six-Model Division of Labor

| Role | Model(s) | Effort | Superpower |
| :--- | :--- | :--- | :--- |
| **Conductor, Chronicler & Prompt Architect** | **Gemini `Neon`** | `High` (main chat) | Orchestration, prompt crafting, moderating 4-thinker debates, Markdown docs, diff sign-off, Git checkpoints, readable digests |
| **Thinking Arena (4-Thinker Council)** | **`Neon-XHigh`** × **`Carbon`** × **`Opus 5.5`** × **`Astra`** (`gpt-6.2-astra`) | `High` → `Ultra` | 3-round all-vs-all ideation & periodic result reviews (`Opus 5.5` & `Neon-XHigh` strictly for ideation/reviews; `Astra` `xhigh`→`ultra` + cold audits) |
| **Coding Forge (Mutual Review)** | **GPT `Sol`** (`gpt-6.2-sol`) × **Gemini `Neon`** (`gemini-4-neon-high`) | `High` → `Ultra` | `Sol` Fast primary coding/debugging + **`Neon High`** Gemini-side cross-family code & diff review |
| **Watchtower & Light Supervision** | **GPT `Terra`** (`gpt-6.1-terra`) + **Gemini `Hydrogen`** (`gemini-4-hydrogen-low`) | Dynamic `Low`/`Med`/`High`+ | `Terra` supervises training/eval runs, GPU/VRAM/NaN checks, raw metric collection; `Hydrogen Low` handles lightweight AGY-side watching |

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
