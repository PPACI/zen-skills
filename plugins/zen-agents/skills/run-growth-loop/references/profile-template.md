# Studio Growth Loop Profile Template (`growth/loop.md`)

Copy this file into `<workspace>/growth/loop.md` and replace every placeholder with workspace-specific paths, channels, skills, and guardrails. Keep all domain/account specifics here so `run-growth-loop` remains 100% portable.

```markdown
# <Studio / Brand Name> — Growth Loop Profile

## 1. Mission & Operating Mode
- **Default Mode:** `factory_training` | `audience_sprint` | `compounding`
- **Channel Mode Overrides (optional):** e.g. `IG/FB: compounding`, `YT/TT: factory_training`
- **Current Testbed / Focus:** <what formats/topics this loop currently produces>
- **Long-Term Destination Audience:** <optional target audience once the factory/skills mature>
- **Reporting Language:** <e.g., concise French with clickable file:// links>

## 2. North Star & Anti-Vanity Rules
- **Primary Objective:** <e.g., 10,000+ views/short, or >= X qualified executive comments/week>
- **Compounding KPIs (post-threshold):** <reach, retention, meaningful comments/shares, follower velocity>
- **Anti-Vanity Filter:** <e.g., discount low-hold autoplay spikes with < 1% engagement and 0 comments>

## 3. State Files, Product Sources & Knowledge Base
- **Workspace Rules:** `<abs-path>/AGENTS.md`
- **Strategy Plan:** `<abs-path>/growth/growth-plan.md`
- **Experiments Journal:** `<abs-path>/growth/experiments-journal.md`
- **Daily Learnings Dir:** `<abs-path>/growth/daily-learnings/`
- **Product Repos / Changelogs (optional, checked in Phase 1):** `<abs-path-to-product-repo>` (`git log -n 5`)
- **Compliance & Support Inboxes (optional, checked in Phase 1):** <e.g., Meta Business Suite Messagerie, YouTube Studio Notices>
- **Durable Memory Note:** `<abs-path-to-knowledge-note>.md`
- **Content Tracker:** <Sheet ID / Notion DB / CSV path>
- **Backlog Floor:** <e.g., >= 10 ready ideas across active pillars>

## 4. Active Channels, Slots & Access Rules
- **Access Tooling:** <e.g., chrome-cdp CLI (strictly without --front), or platform API>
- **Channels & Cadence:**
  - `<Channel A>` (`<handle>`): <cadence, optimal slot, format rules, platform-split exclusions>
  - `<Channel B>` (`<handle>`): <cadence, optimal slot, format rules>
- **Anti-Cannibalization Rules:** <e.g., max 1 deliverable/day per channel; skip if slot already occupied>
- **Publishing Authorization:** <explicitly state whether autonomous scheduling of `SHIP`-verified items is authorized or requires confirmation>

## 5. Subagents, Format Skills & Checks
- **Producer Subagent:** `<subagent-type>` (loads `<format-skill>` + toolkit skills)
- **Independent Reviewer Subagent (read-only):** `<reviewer-subagent>` (loads `<review-skill>` + active Format Skill `## QA Rubric`)
- **Specialist Subagents (optional):** <e.g., `audio-producer`, `image-generator`>
- **Content Ops Subagent:** `<ops-subagent>` (metrics sync, backlog refill, copy, durable archiving)
- **Deterministic Preflight Checks:** <e.g., unit tests, lint, contact-sheet inspection before final export>
- **Deliverables per Cycle:** <e.g., 1 focused deliverable or 1-2 A/B variants>

## 6. Authorized Self-Improvement Levers & Hard Guardrails
- **Authorized Levers:**
  - Workspace skills (`<workspace>/.agents/skills/`)
  - Workspace agents (`<workspace>/.agents/agents/`) — keep reviewer strictly read-only
  - Workspace templates/code (`<workspace>/...`)
  - Durable memory note (`~/.agent-knowledge/...`)
- **Meta-Skill Policy:** Propose improvements to `run-growth-loop` in report section (f); do not auto-commit/push public skill repos.
- **Hard Guardrails:**
  - Never commit or push public Git repositories automatically.
  - Never expose secrets.
  - Spend caps: <e.g., $10/month audio API hard cap>.
  - Disposable artifacts cleanup: <path to delete once durable archive is verified>.
  - Tab/resource hygiene: close every opened browser tab and verify zero remain.
```
