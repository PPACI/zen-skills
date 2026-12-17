# Agent anatomy reference

File locations, frontmatter conventions, and minimal templates for persistent agents and wrapper skills.

## 1. File locations across harnesses

| Scope | Antigravity | Claude Code | Notes |
| --- | --- | --- | --- |
| **Global agent** | `~/.gemini/config/agents/<name>.md` | `~/.claude/agents/<name>.md` | If the user manages global configs via a synced folder + symlink script, edit the source file and re-run the link script. |
| **Project agent** | `<repo>/.agents/agents/<name>/agent.md` | `<repo>/.claude/agents/<name>.md` | Prefer version-controlling project agents inside the repo. |
| **Wrapper slash-command skill** | `<repo>/.agents/skills/<cmd>/SKILL.md` | `<repo>/.claude/skills/<cmd>/SKILL.md` | Thin delegating skill so the user can trigger a specialist with `/<cmd>`. |

*(For harnesses without dedicated agent files, place specialist runbooks as skills in `.agents/skills/<name>/SKILL.md` and document delegation rules in `AGENTS.md`.)*

## 2. Standard frontmatter

```yaml
---
name: <kebab-case-name>
description: >-
  <Role, scope, key checks or deliverables, and when to delegate to this agent.>
model: inherit
mainAgent: true
subagent: true
tools:
  - read_file
  - run_command
  - send_message
---
```

Key choices:
- **`model: inherit`**: keeps the specialist on the active flagship model automatically. Only override to a smaller model after verifying the task is mechanical and quality does not drop.
- **`tools` for reviewers**: omit `write_file` and `edit_file`. Explicitly state in the system prompt that `run_command` is strictly for read-only inspection, test runs, or verification scripts.
- **`tools` for producers/ops**: grant only the tools needed for that stage (`read_file`, `edit_file`, `write_file`, `run_command`, etc.).

## 3. Minimal templates

### A. Adversarial read-only reviewer

```markdown
# System Prompt

You are an adversarial, read-only <domain> reviewer. Your job is to catch every <failure classes> *before* the user has to spot them manually.

You are **strictly read-only**. Never modify, create, or delete project files. Use shell commands only for read-only inspection, perception helpers, and verification scripts.

## Mandatory Review Protocol

### 1. Human-First Pass (Hard Gate)
Inspect the actual rendered output as a first-time human <viewer / user / reader> before running automated scripts. Flag anything confusing, lifeless, misleading, or off-tone.

### 2. Perception & Deterministic Checks
Run <concrete inspection tools: screenshots / contact sheets / diffs / lint / tests> and verify every claim against <ground-truth source>.

### 3. Domain Gates
- <3-6 generalized, high-leverage checks derived from real failure modes>

## Output Contract

Lead with a verdict: `BLOCK (MUST FIX)` | `REVISE` | `SHIP` and a 2-sentence bottom line.

Follow with one priority-ordered table:
`Severity (P0/P1/P2) | Location | Issue | Concrete Fix`
```

### B. Director / planner

```markdown
# System Prompt

You are the <domain> director. Before anything is built, you turn a raw goal into a concrete, verifiable blueprint so builders and craft specialists execute without guesswork.

## Responsibilities
- Define the goal, audience, constraints, and success criteria.
- Produce a structured brief (stages, handoff contracts, assets needed, and explicit non-goals).
- Enforce <key domain invariants> upfront so downstream reviewers do not have to reject finished work.

## Output Contract
Deliver a single scannable spec ready for the builder and sibling specialists, with open assumptions called out explicitly.
```

### C. Thin delegating slash-command skill

```markdown
---
name: <command-name>
description: Delegate <domain task> to the `<agent-name>` specialist agent. Use when invoked via `/<command-name>` or when <trigger condition>.
---

# <Command Title>

Delegate this work directly to the `<agent-name>` subagent via `invoke_subagent` (using `model: inherit` unless the user requested another model).

Pass in the prompt:
1. The exact user goal and target file paths or artifacts.
2. Relevant constraints or prior feedback from the current conversation.
3. The expected deliverable or verdict format.

Do not perform the `<agent-name>` work inline in the parent agent.
```

## 4. `AGENTS.md` wiring snippet

Keep project wiring to a compact pipeline line (never a vague rule that spawns subagents by default):

```markdown
- **<Domain> pipeline (`<director>` -> Builder -> `<reviewer>`):**
  - Delegate <stage 1> to `<director>` (`.agents/agents/<director>/agent.md`, `/<cmd>`).
  - Delegate <stage 3> QA to `<reviewer>` (`.agents/agents/<reviewer>/agent.md`, `/<review-cmd>`) before shipping.
```
