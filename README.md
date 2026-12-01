# StarForge — Dual-Family Research & Engineering Plugin

**Elements (`Neon` · `Carbon` · `Hydrogen`) × Cosmos (`Astra` · `Sol` · `Terra`)**

A compact, self-contained, zero-dependency Antigravity plugin & skill (`starforge`) uniting the full **Gemini family** and **Codex/GPT family** with ARIS's long-horizon scientific discipline — all recorded in clean **Markdown** with safe Git checkpointing.

## Six-Model Division of Labor

| Role | Model(s) | Effort | Superpower |
| :--- | :--- | :--- | :--- |
| **Conductor, Chronicler & Prompt Architect** | **Gemini `Neon`** | `High` (main chat) | Orchestration, prompt crafting, moderating debates, Markdown docs, diff sign-off, Git checkpoints |
| **Thinking Arena (Battle)** | **Gemini `Carbon`** × **GPT `Astra`** (`gpt-6.2-astra`) | `High` → `Ultra` | `Carbon` pushes bold/fancy ideas; `Astra` enforces rigor, novelty limits, and cold integrity audits |
| **Coding Forge (Mutual Review)** | **Gemini `Hydrogen`** × **GPT `Sol`** (`gpt-6.2-sol`) | `High` → `Ultra` | Dual-family implementation, debugging, and mandatory cross-family diff/bug review |
| **Watchtower** | **GPT `Terra`** (`gpt-6.1-terra`) | Dynamic `Low`/`Med`/`High`+ | Supervising training/eval runs, GPU/VRAM/NaN checks, raw metric collection |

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
