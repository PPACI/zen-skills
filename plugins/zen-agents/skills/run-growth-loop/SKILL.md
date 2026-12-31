---
name: run-growth-loop
description: Use when invoked via /run-growth-loop, when running a recurring autonomous content-growth, analytics-harvest, and creative-production loop across social or editorial channels, or when self-improving a studio's format skills, QA rubrics, and distribution workflows from live audience telemetry.
---

# Run growth loop

Run a closed-loop, evidence-driven content production and self-improvement cycle for any channel, format, or audience. Separates the **invariant 5-phase learning loop** (this skill) from the **studio profile** (`<workspace>/growth/loop.md` or caller-specified path) so the same autonomous factory can be trained on one niche and ported intact to any other audience.

## Studio profile contract

Read the studio profile first (default: `<workspace>/growth/loop.md`, or the path supplied in the prompt). See [references/profile-template.md](references/profile-template.md) for the full schema. If no profile exists yet, draft one with the user before running an unattended cycle. Explicit constraints in the run prompt override the studio profile for that cycle (propagate them verbatim to subagents and flag any drift at the end so the schedule prompt or profile can be realigned).

The profile declares:
- **Operating mode** (`factory_training` | `audience_sprint` | `compounding`), with optional per-channel `channel_modes` overrides when mature channels graduate faster than lagging ones
- **North Star & anti-vanity rules** (target metrics plus filters against empty autoplay reach)
- **Channels, slots & access rules** (analytics sources, compliance/inbox surfaces, publishing cadence, anti-cannibalization rules, browser/API constraints)
- **State files, product sources & tracker** (strategy doc, experiment journal, daily learnings folder, backlog/tracker, and optional product repos/changelogs)
- **Agents & format skills** (producer, strictly read-only independent reviewer, optional audio/media specialist, content ops)
- **Authorized levers & hard guardrails** (which skills/templates/code may be edited, spend caps, git/publishing safety)
- **Reporting language & format**

### Operating modes

| Mode | Primary goal | Pivot / kill behavior |
| --- | --- | --- |
| `factory_training` | Harden production skills, QA rubrics, creative range, and ops reliability on a testbed domain | Never force a premature niche kill; grade each cycle on craft lift, bottleneck removal, and reusable skill upgrades |
| `audience_sprint` | Hit a defined reach or conversion threshold inside a fixed batch | Enforce pre-registered falsifiable Pass/Kill gates without moving goalposts |
| `compounding` | Grow durable reach, retention, conversation, and follower/subscriber velocity with no fixed ceiling | Double down on winning `(format x channel)` loops while allocating controlled A/B slots to new bets |

---

## Workflow

### Phase 1 — Context & live telemetry harvest

1. Read the studio profile, workspace rules (`AGENTS.md`), strategy doc, experiment journal, durable knowledge notes, and the **newest entry** in the daily learnings directory (inheriting continuity of editorial taste and conviction, not just numbers). When product repositories or changelogs are declared in the profile, also inspect recent commits/releases so Phase 2 plans on today's real capabilities rather than yesterday's limits.
2. Harvest live metrics for recent deliverables across every active channel listed in the profile (views/impressions, early hold/retention curve, average watch/read depth, full completion, likes, comments, shares, saves, follows/subs, geo/audience splits, active ops defects such as dropped captions or missing tags, and platform inbox/support/compliance notices). Respect all channel access constraints (for example, background-tab execution without stealing OS focus).
3. Delegate syncing the collected metrics into the workspace tracker and experiment journal to the designated content-ops subagent. Never self-report unverified numbers. Whenever an additional parallel subagent runs alongside Phases 1–4 (for example, community engagement or inbox triage), assign strictly disjoint file write ownership and a single exclusive owner of any shared browser/API session until it confirms all tabs closed before Phase 5 starts.

### Phase 2 — Parallel 4-agent strategic diagnosis

Spawn **4 parallel read-only `research` subagents** (preferring a high-reasoning model when available) with the verified metrics AND paths to the actual source artifacts (drafts, scripts, layouts, captions, audio/render reports, or exported assets) of recent drops:

1. **Attention & Retention Analyst** — Diagnose opening drop-off, mid-piece pacing, ending/CTA placement relative to actual exit time, and comment/follow friction.
2. **Format & Craft Innovator** — Propose structural, visual, audio, narrative, or tooling leaps that escape local maxima rather than repainting yesterday's template.
3. **Distribution & Packaging Optimizer** — Audit titles, captions, tags, slots, cross-platform splits, bio/storefront positioning, binge linking, and publishing bugs.
4. **Adversarial Skeptic** — Challenge weak narratives, small-sample noise, survivorship bias, vanity autoplay reach, and effort-vs-impact tradeoffs; propose the sharpest falsifiable A/B test with exact `H+24` and `H+48` Pass/Kill thresholds.

**Polite-Perfect QA Trap Rule:** If internal QA scored near-perfect across 3 consecutive drops while real audience retention or conversion stayed flat — or while passive retention surged even as share, comment, like, or follow rates collapsed — the Skeptic MUST audit and challenge the **Format Skill's QA Rubric itself** (and propose removing or tightening stale rules), not just the latest piece.

Synthesize the four reports into `<daily_log_dir>/YYYY-MM-DD.md` (local date) containing:
- Live metrics snapshot & ops defects observed
- Current distance to North Star (and operating mode status)
- Ranked hypotheses & levers
- Applied Phase 3 self-improvements
- Today's 1–2 falsifiable A/B briefs with explicit isolated variables and `H+24`/`H+48` Pass/Kill gates
- A candid prose **Editorial & Growth Journal** continuing yesterday's artistic sensibility and growth thesis

### Phase 3 — Bounded self-improvement

Apply validated, high-leverage improvements strictly within the `authorized_levers` declared in the studio profile (format skills, QA rubrics, ops checklists, templates, or studio config):

- **Reviewer independence invariant:** Keep the reviewer strictly read-only and separate from producers; never weaken its rubric or strip its off-rubric critic pass to make pieces pass.
- **Anti-churn rule:** Do not rewrite shared engine or core library code speculatively. Only touch shared plumbing when live telemetry or reproduction proves a concrete structural bottleneck.
- **Closed-loop ops rule:** Every publishing or distribution defect observed in Phase 1 (stripped hashtags, empty captions, double-posted slots, broken links) MUST produce a verifiable pre-submit or post-submit assertion in the ops skill during Phase 3 — never merely a prose reminder.
- **Safety guardrails:** Never commit or push public Git repositories automatically, never expose secrets, and never exceed budget caps declared in the profile.
- **Meta-skill check (`run-growth-loop`):** Record any friction, blind spot, or missing guardrail encountered in `run-growth-loop` itself during the cycle so you can propose concrete, minimal upgrades in the final report (do not silently mutate public/global skill repos mid-run unless explicitly instructed).

### Phase 4 — Production & mandatory independent QA

1. If the idea backlog for active pillars is below the profile's floor, delegate refilling high-leverage ideas to the content-ops subagent.
2. Produce the cycle's deliverables matching today's A/B brief(s) by delegating execution to the workspace's producer subagent(s) (loading the active Format Skill and any specialist subagents such as audio or screen capture).
3. Run the deterministic build, test, and inspection checks declared in the profile before final export.
4. **Mandatory independent QA:** Never self-review. Hand every final deliverable to the strictly read-only reviewer subagent graded against the active Format Skill's rubric. Only **`SHIP`** verdicts may be scheduled or published. Cap polish iterations at **at most 2 focused passes**; if a premise fails core cold-scroll/comprehension gates, rethink rather than over-polishing.

### Phase 5 — Archive, schedule, cleanup & executive report

1. Delegate archiving verified `SHIP` deliverables and reusable assets to durable storage and updating the tracker to the content-ops subagent.
2. Schedule verified deliverables into optimal non-cannibalizing slots across active channels (skipping platforms already occupied for that day or excluded by the platform-split rule). Never trust a submit-button click alone: reload each platform's scheduled/content list view post-submit and assert the entry is actually scheduled (not left in draft or placeholder-caption state), with hydrated copy, tags, links, and exact target timestamp.
3. Delete disposable local build artifacts only after durable archive and post-reload list-view scheduling verification are confirmed.
4. **Resource & browser hygiene (non-negotiable):** Close every browser tab opened or used during Phases 1 and 5 (never closing pre-existing user tabs) and verify zero used tabs remain. Run this cleanup immediately even if Phases 4–5 stop early or are skipped.
5. Deliver a concise executive report in the profile's reporting language with clickable `file://` links:
   - **(a) Live Metrics & Distance to Objective** — fresh cross-channel snapshot and gap to North Star (or mode status).
   - **(b) Concrete Improvements Applied** — every skill, agent, template, or distribution change applied today with verification proof.
   - **(c) Causal Link to Objective** — exact mechanism connecting each change to the bottleneck it removes (reach, early hold, mid-roll depth, comment/share/follow conversion, or ops reliability).
   - **(d) Expectations & Falsifiable Gates** — for each deliverable: hypothesis, isolated variable vs baseline, and exact `H+24`/`H+48` Pass/Kill thresholds per channel.
   - **(e) Delivery, Spend & Ops Proof** — link to today's `daily-learnings/` file, independent reviewer QA verdicts, verified scheduled slots/URLs, spend status, tab-cleanup confirmation, and any blocked item.
   - **(f) Proposals to Improve `run-growth-loop`** — 0–3 concrete, evidence-backed improvements to this meta-skill or the studio profile observed during today's run (or `"None this cycle"`).
   - **(g) Candid Journal (Editorial & Growth Vision)** — natural prose paragraphs (never tables or dry KPI recaps): honest assessment of where the studio stands, what surprised you or created doubt, how editorial/artistic taste evolved since yesterday, and how the growth thesis is maturing.
