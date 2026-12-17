# History mining reference

Read-only guide for inspecting local conversation logs and repositories during an initial workflow audit (Mode 1).

## 1. Where conversation logs live

Check whichever harnesses exist on the user's machine; skip missing directories cleanly.

| Harness | Local transcript location | Notes |
| --- | --- | --- |
| **Antigravity** | `~/.gemini/antigravity/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` | User turns have `"source": "USER_EXPLICIT"` and `"type": "USER_INPUT"`. Tool calls appear in `"tool_calls"` on `"PLANNER_RESPONSE"` records. If `ANTIGRAVITY_LS_ADDRESS` and `ANTIGRAVITY_CSRF_TOKEN` are set, `ConversationService/ListConversations` returns titles, project IDs, and parent links (`includeArchived: true`). |
| **Claude Code** | `~/.claude/projects/<encoded-path>/*.jsonl` | JSONL session transcripts grouped by project folder; user messages have `"type": "user"`. |
| **Codex** | `~/.codex/sessions/**/*.jsonl` | Session transcripts organized by date. |

Also inspect existing agent definitions and git history so the audit sees what is already built:
- Global agents: `~/.gemini/config/agents/`, `~/.claude/agents/`, and any symlink target folder.
- Project agents: `.agents/agents/`, `.claude/agents/`, and `git log --oneline -- .agents/` inside active workspaces.

## 2. Extraction strategy (stay fast and within context)

Never read raw transcripts line-by-line into the model context. Run a small read-only Python script that filters by file modification time (`--days N`, default 90 or user's choice) and outputs a compact structured summary to a scratch file:

1. **Group by workspace / project** (from folder path, conversation metadata, or file paths touched in tool calls).
2. **Extract only high-signal user turns**:
   - Strip system wrappers/metadata blocks.
   - Keep opening prompts (what workflows start repeatedly) and corrective turns (cues like *"should have caught"*, *"too rigid"*, *"always do"*, *"from now on"*, *"next time"*, *"improve"*, *"review"*, *"pipeline"*, *"format"*, *"tone"*, *"split"*, *"audit"*, plus equivalent phrases in the user's language).
3. **Count workflow clusters**:
   - Repeated deliverable types (e.g. PR reviews, vertical videos, job applications, UI polish, social posts, incident triage).
   - Sessions with high user-turn count (often signals missing upfront planning or missing automated review).
   - Existing `agent.md` edits and ad-hoc `define_subagent` invocations (shows roles the user already improvised).

## 3. Turning clusters into team recommendations

For each recurring cluster, ask four gating questions before recommending an agent:

1. **Frequency**: Did this workflow appear across multiple sessions (or will it run regularly)? One-offs do not need an agent.
2. **Judgment vs mechanics**: Does it require distinct taste, persona, domain rigor, or adversarial critique? Purely deterministic steps belong in a script or skill, not an agent.
3. **Role conflict**: Does the builder benefit from an independent critic (fresh context, read-only tools) or an upfront director? If yes, split the pipeline rather than creating one bloated generalist.
4. **Scope**: Does this role apply across multiple projects (global agent) or only inside one repository/domain (project agent)?

## 4. Privacy hygiene

When mining logs to build agents—especially if any output will be shared or committed to a public repo:
- Never copy secrets, API keys, personal identifiers, private URLs, or confidential customer data into agent prompts.
- Abstract specific incidents into general behavioral rules ("verify every numeric claim against the ground-truth source folder" rather than quoting private figures).
