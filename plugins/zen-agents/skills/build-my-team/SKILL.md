---
name: build-my-team
description: Use when invoked via /build-my-team, when auditing conversation history (weeks or months) to discover recurring workflows and design a skill-first team, creating a new skill or private project agent, turning user feedback or experiment results into durable rule updates, propagating changes across sibling skills or agents, or auditing and pruning an existing setup.
---

# Build my team

Design, bootstrap, and evolve a **skill-first** workflow setup from real conversation history, feedback, and outcomes.

## Core principles

- **Skill-first, minimal `AGENTS.md`**: keep `AGENTS.md` to enduring always-on preferences and personal/project context. Package recurring workflows, craft recipes, and independent review protocols as **portable skills** (`SKILL.md` + optional `references/`) rather than standalone persistent agents.
- **Dynamic subagents for independent review**: when a workflow needs fresh context or adversarial critique, have the skill spawn a **strictly read-only subagent** at runtime (`define_subagent` with `EnableWriteTools: false` + `invoke_subagent` using `model: inherit`). Reserve persistent repo-local `agent.md` definitions strictly for private, project-specific pipelines with dedicated multi-stage roles.
- **Trust ratchet & anti-sprawl**: every human catch or validated win should prevent the same mistake next time, but never create a skill or agent for one-off tasks or chores already solved by a simple command.
- **Human first, tools second**: reviewers judge as the real audience, user, or stakeholder first; automated checks and perception scripts give the reviewer eyes, never a pass for lifeless or broken output.

## Modes

Pick the mode matching the request and read its reference file when needed:

### Mode 1: Initial workflow audit (bootstrap from history)

Read [references/history-mining.md](references/history-mining.md) for log locations, safe Python extraction, gating questions, Team Blueprint format, and privacy hygiene.

1. Confirm the time window (default 2-3 months) and inventory existing global and project skills/agents so proposals build on what exists.
2. Mine real workflow signals: repeated manual steering, missing review stages, locked recipes, global vs project scope split, and a do-not-automate list.
3. Present a **Team Blueprint** (defaulting to portable skills; proposing persistent `agent.md` roles only for private project pipelines) and pause for approval before creating files.

### Mode 2: Create a skill (or private project agent)

Apply these defaults unless overridden:

- **Portable skill (default)**: `<plugin-or-skills-dir>/<verb-phrase>/SKILL.md` (conversational action name like `pitch-me-ui` or `ask-the-council`, frontmatter strictly `name` + `description` starting with `Use when`, heavy details moved to `references/`). Place reusable helper scripts in a skill's `scripts/` folder, never trapped inside `.agents/agents/<role>/`.
- **Independent review inside a skill**: instruct the skill to spin up a read-only subagent (`model: inherit`, no write/edit tools — via `define_subagent` + `invoke_subagent`, or a generic read-only subagent with assembled references prepended on harnesses without `define_subagent`), give it concrete perception checks (rendered frames, diffs, lint/slop scripts), and require a contracted verdict (`BLOCK / REVISE / SHIP` + priority-ordered `Severity | Location | Failure | Concrete fix` table).
- **Private project agent (exception only)**: use repo-local `.agents/agents/` only when a private project has its own dedicated multi-stage pipeline (Director -> Builder -> Reviewer) that stays bound to that workspace. Keep project `AGENTS.md` wiring to 1-2 lines.
- **Guardrails**: add explicit cost caps or "never publish, send, or delete irreversibly without explicit confirmation" gates wherever external services or public channels are involved.

### Modes 3–5: Tune, propagate, and audit

Read [references/tuning-and-audit.md](references/tuning-and-audit.md) for the full checklists:

- **Mode 3 (Tune from feedback or data)**: diagnose root cause, generalize the principle, add a concrete perception/deterministic check, preserve praised wins, and separate observed A/B winners from untested hypotheses.
- **Mode 4 (Propagate across siblings)**: update every affected sibling skill, project agent, and `AGENTS.md` in one pass while keeping each rule owned by the right layer.
- **Mode 5 (Periodic audit and prune)**: check human-first vs engineer-bias ordering, migrate redundant standalone agents into portable skills, resolve drift/contradictions, and prune bloat.

Never mutate global `AGENTS.md` or personal skill/agent definitions silently mid-task; state the proposed diff and confirm first.
