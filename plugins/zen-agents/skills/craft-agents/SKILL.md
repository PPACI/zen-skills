---
name: craft-agents
description: Use when invoked via /craft-agents, when auditing conversation history (weeks or months) to discover recurring user workflows and propose a team of specialist agents and pipelines, creating a new persistent primary agent or subagent, turning user feedback or experiment results into durable agent improvements, propagating a rule or workflow change across sibling agents, or auditing and pruning existing agents. Also proactively load this skill at the end of any substantial session that used agents or subagents (or surfaced repeated quality feedback) to check whether agents can be tuned, propagated, pruned, or added.
---

# Craft agents

Design, bootstrap, and evolve specialist agents (both primary `mainAgent` roles and delegated `subagent` roles) from real user workflows, feedback, and outcomes.

## Core principles

- **Trust ratchet**: specialist agents exist so the user can delegate recurring craft and review with growing autonomy instead of micromanaging every iteration. Every human catch or validated win should make the team smarter next time.
- **Anti-sprawl**: never recommend or create agents for one-off tasks, generic single-file edits, or chores already solved by a script or a single skill. Agentify only recurring workflows that need distinct judgment, taste, independent adversarial review, or a locked production recipe.
- **Role separation**: for craft-heavy or multi-stage work, separate **Director / Strategist** (plans before building) -> **Builder** (executes) -> **Adversarial Read-Only Reviewer** (audits before delivery), adding narrow craft or ops specialists only when a step repeats with its own domain rules.
- **Human first, tools second**: reviewers judge as the real audience, user, or stakeholder first; automated checks and scripts give the agent sensory perception, never a pass for lifeless or broken output.

## Mode 1: Initial workflow audit (bootstrap a team from history)

Use when the user asks to analyze their past conversations and design an agent team or pipelines from scratch (or expand an existing setup).

1. **Confirm window and scope**: default to the last 2-3 months (or the user's requested window, e.g. 6 months) across available local conversation logs and active repositories. See [references/history-mining.md](references/history-mining.md) for log locations and safe extraction scripts across Antigravity, Claude Code, and Codex.
2. **Inventory existing agents and skills** (global and project-level) so proposals build on what exists instead of duplicating it.
3. **Mine real workflow signals** from user turns and edit histories:
   - **Repeated manual steering**: the same taste, structure, or quality corrections given across multiple sessions.
   - **Missing pipeline stage**: work that took repeated rework because no one planned direction upfront or reviewed independently before handoff.
   - **Locked recipes**: tones, visual systems, editorial formats, or operational runbooks the user approved and wants reused consistently.
   - **Scope split**: cross-repo personal craft (belongs in global agents) vs repository-bound production pipelines (belongs in project `.agents/agents/`).
   - **Do-not-agentify list**: recurring tasks better kept inline or turned into a plain script/skill.
4. **Present a Team Blueprint before writing files**:
   - Ranked table: `Agent | Primary / Sub | Scope (global / project) | Pipeline stage | Evidence from history | Perception tools | Slash-command skill?`
   - **Pipelines**: explicit stage order and handoff artifacts between agents (e.g. brief -> build -> review -> publish prep).
   - **Explicitly not agentified**: 2-4 workflows intentionally left without a dedicated agent, with brief reasons.
5. **Pause for approval**, then materialize only the approved agents using Mode 2.

## Mode 2: Design and create an agent (or pipeline)

Consult [references/agent-anatomy.md](references/agent-anatomy.md) for harness-specific paths, frontmatter, and templates.

Apply these defaults unless the user specifies otherwise:

- **Scope**: personal cross-repo craft goes in the global agents folder; project-specific roles live in the repository's `.agents/agents/` directory so they travel with the codebase.
- **Model**: default to `model: inherit` (or the harness equivalent) so specialist agents automatically track the user's active flagship model rather than staying pinned to an older or weaker tier. Pin a cheaper model only for verified high-volume mechanical tasks.
- **Invocation**: enable both standalone primary use and subagent delegation (`mainAgent: true`, `subagent: true` where supported) when the user may either start a focused session with that specialist or delegate to it.
- **Least-privilege tools**:
  - Reviewers are **strictly read-only** (no file write/edit tools). A reviewer that can edit silently hides systemic issues instead of surfacing blockers cleanly.
  - Grant write, shell, or external tools only to roles that actually produce artifacts or operate external systems.
- **Give the agent eyes**: whenever quality depends on visuals, audio, layout, timing, or external data, equip the agent with concrete perception checks (rendered frames, contact sheets, safe-zone overlays, spectrograms, pixel-width math, schema/lint/slop scripts) in its mandatory protocol.
- **Guardrails**: include explicit cost caps, API caching/preflight checks, or "never publish, send, or delete irreversibly without explicit user confirmation" gates wherever external services or public channels are involved.
- **Contracted output**: define a fixed verdict and output layout (e.g. `BLOCK / REVISE / SHIP` + priority-ordered `Severity | Location | Failure | Concrete fix` table) so orchestrators and humans can act in seconds.
- **Wiring**:
  - For project agents the user invokes directly, pair the agent with a thin delegating skill (`.agents/skills/<command>/SKILL.md`) for slash-command access.
  - Register the agent's trigger, boundary, and pipeline position in the project's `AGENTS.md` (keep it to 1-2 lines per agent; never create a catch-all rule that spawns subagents on every task).

## Mode 3: Tune from feedback or real-world data

Use whenever the user spots a miss ("the reviewer should have caught this"), reinforces a win ("keep doing this"), or shares real-world metrics or A/B test results.

1. **Diagnose the root cause** before editing:
   - Missing gate or criterion?
   - Vague wording the agent rationalized past?
   - Sensory blind spot (agent lacked a way to inspect the real output)?
   - Contradiction with another rule or upstream agent?
2. **Generalize the lesson**: encode the underlying principle, never a brittle rule tied to one single file, example, or date.
3. **Add a concrete check**: if the miss happened because the agent could not observe the flaw, add the exact command, artifact inspection step, or rubric needed to catch the whole class of failures next time.
4. **Preserve positive wins**: when the user praises a specific pattern, codify *why* it worked so future runs do not regress.
5. **Separate evidence from hypotheses**:
   - Promote real-world metrics and A/B test winners into default agent rules only when backed by observed outcomes.
   - Keep active experiments and untested hunches in a project experiment log rather than hardcoding them into prompts.
6. **Escalate trust**: once a reviewer consistently catches the user's failure modes, instruct the orchestrator to auto-apply routine reviewer fixes and interrupt the user only for real blockers and final sign-off.

## Mode 4: Propagate across pipeline siblings

Whenever a rule, format, storage location, or quality bar changes on one agent:

1. List every sibling agent in the same pipeline (strategist/director, builder, craft specialists, reviewer, publisher/ops), plus wrapper skills and `AGENTS.md`.
2. Update all affected siblings in one pass so upstream agents produce what downstream reviewers require and no agent retains retired instructions.
3. Keep each rule owned by the right stage (do not copy-paste an entire reviewer rubric into a director; give each role its side of the contract).

## Mode 5: Periodic audit and prune

Run on request or after several rounds of edits on an active agent team:

1. **Human-first vs engineer-bias audit**: inspect reviewers for signs they grade technical telemetry, regex scores, or surface metrics while missing user comprehension, taste, visual affordance, or purpose. Reorder protocols so human-perspective evaluation is Gate 1.
2. **Contradiction and drift check**: compare sibling agent prompts and `AGENTS.md` for conflicting targets, outdated tool names, or stale workflow paths.
3. **Prune bloat**: merge duplicate rules, delete rules from pivoted workflows, and remove narrow steering workarounds that only existed for older model limitations.
4. **Cost and ROI check**: flag agents that are rarely useful, spawn unnecessary multi-agent overhead on simple work, or trigger avoidable external API spend.

## Proactive behavior

Load this skill proactively at the end of any substantial session that relied on agents or subagents, or whenever recurring manual feedback, repeated multi-turn rework, or a missing specialist role surfaces:

- Run a quick end-of-session check: did a reviewer miss something the user caught, did a validated pattern emerge worth locking in, or does a rule change need propagation to sibling agents?
- Propose the concrete agent creation, feedback tuning, or pipeline propagation concisely (2-3 lines: what gap appeared, which agent to create or update, and the generalized rule). Skip the proposal if the agents already performed cleanly with nothing worth changing.
- Apply edits to project agents once the user agrees (or directly when the user has already granted standing permission for that project's agents).
- Never mutate global instructions or personal agent definitions silently mid-task; state the proposed diff and confirm first.
