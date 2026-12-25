# History mining reference

Read-only guide for inspecting local conversation logs and repositories during an initial workflow audit (Mode 1 of `build-my-team`).

## 1. Where conversation logs live

Check whichever harnesses exist on the user's machine; skip missing directories cleanly.

| Harness | Local transcript location | Notes |
| --- | --- | --- |
| **Antigravity** | `~/.gemini/antigravity/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` | User turns have `"source": "USER_EXPLICIT"` and `"type": "USER_INPUT"`. Tool calls appear in `"tool_calls"` on `"PLANNER_RESPONSE"` records. If `ANTIGRAVITY_LS_ADDRESS` and `ANTIGRAVITY_CSRF_TOKEN` are set, `ConversationService/ListConversations` returns titles, project IDs, and parent links (`includeArchived: true`). |
| **Claude Code** | `~/.claude/projects/<encoded-path>/*.jsonl` | JSONL session transcripts grouped by project folder; user messages have `"type": "user"`. |
| **Codex** | `~/.codex/sessions/**/*.jsonl` | Session transcripts organized by date. |

Also inspect existing skills, agents, and git history so the audit sees what is already built:
- Global skills & agents: `~/.gemini/config/skills/`, `~/.gemini/config/agents/`, `~/.claude/skills/`, `~/.claude/agents/`, and any symlink target folder.
- Project files: `.agents/skills/`, `.agents/agents/`, `.claude/`, and `git log --oneline -- .agents/` inside active workspaces.

## 2. Extraction strategy (stay fast and within context)

Never read raw transcripts line-by-line into the model context. Run a small read-only Python script that filters by file modification time (`--days N`, default 90 or user's choice) and outputs a compact structured summary to a scratch file:

1. **Group by workspace / project** (from folder path, conversation metadata, or file paths touched in tool calls).
2. **Extract only high-signal user turns**:
   - Strip system wrappers/metadata blocks.
   - Keep opening prompts (what workflows start repeatedly) and corrective turns (cues like *"should have caught"*, *"too rigid"*, *"always do"*, *"from now on"*, *"next time"*, *"improve"*, *"review"*, *"pipeline"*, *"format"*, *"tone"*, *"split"*, *"audit"*, plus equivalent phrases in the user's language).
3. **Count workflow clusters**:
   - Repeated deliverable types (e.g. PR reviews, vertical videos, job applications, UI polish, social posts, incident triage).
   - Sessions with high user-turn count (often signals missing upfront planning or missing independent review).
   - Repeated ad-hoc `define_subagent` invocations or custom prompt templates (shows reusable workflows ready to become skills).

## 3. Turning clusters into skill-first recommendations

For each recurring cluster, ask four gating questions before recommending anything:

1. **Frequency**: Did this workflow appear across multiple sessions (or will it run regularly)? One-offs stay inline.
2. **Skill vs script vs `AGENTS.md`**: Always-on preferences belong in `AGENTS.md` (1 line). Pure deterministic tasks belong in a script. Recurring multi-step workflows, taste rubrics, and independent reviews belong in a **portable skill**.
3. **Need fresh eyes?**: If the builder benefits from an independent critic, have the skill spawn a **read-only subagent** dynamically at runtime rather than creating a standalone global agent file.
4. **Private project agent exception**: Only recommend a persistent `.agents/agents/` definition when a private project has its own dedicated multi-stage production pipeline bound strictly to that workspace.

## 4. Team Blueprint format (pause before creating files)

Present the audit as a **Team Blueprint** and wait for approval before creating any files:

- **Ranked table**: `Name | Packaging (Skill / Skill + read-only subagent / Private project agent) | Scope (public / private / project) | Evidence from history | Perception checks`
- **Pipelines**: stage order and handoff artifacts for any multi-stage project workflow.
- **Explicitly left inline**: 2-4 recurring workflows intentionally kept out of skills/agents, with brief reasons.

## 5. Privacy hygiene

When mining logs—especially if any output will be shared or committed to a public repo:
- Never copy secrets, API keys, personal identifiers, private URLs, or confidential customer data into skills or prompts.
- Abstract specific incidents into general behavioral rules ("verify every numeric claim against the ground-truth source folder" rather than quoting private figures).
