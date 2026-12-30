---
name: prep-the-pitch
description: Use when invoked via /prep-the-pitch, when preparing a product demo, sales pitch, or domain-enablement brief for specialized buyers or practitioners, when a technical builder needs to master the buyer's jargon, roles, regulations, and UI-to-value story before a client meeting, or when stress-testing a pitch and onboarding/help UX against an adversarial domain expert.
---

# Prep the pitch (`/prep-the-pitch`)

Turn a real product codebase and domain context into a **code-grounded, domain-fluent sales enablement and demo playbook** — so a technical builder can walk into a room of domain experts, explain every screen and metric in operational terms, disarm incumbent skepticism, and leave with genuine co-design buy-in.

## When to skip

Skip for generic marketing copywriting without a concrete product or audience, or for pure visual UI design exploration (use `pitch-me-ui` or `map-the-ux` instead).

## Core principles

1. **Code-grounded, never slide-deck fluff**: inspect the actual routes, widgets, verbatim UI labels, badge/color states, and backend alert strings first. Never pitch a hypothetical feature or leave an unexplained label on screen that could blindside the presenter live.
2. **Builder credibility over fake expertise**: coach the presenter to own their technical/product role honestly (*"I am not here to teach you your craft — I am here to show what we already automate on your real data and tune it to how you work"*). Domain experts spot fake domain authority in seconds, but deeply respect builders who did their operational homework.
3. **Operational value & Show, Don't Tell before architecture**: explain every widget by the real-world decision, time budget, and regulatory constraint it solves — never by its database tables or model names. Apply **`show-dont-tell`** (`Editorial, Playbook & Pitch`): anchor every claim in a live product screen on real buyer data or one concrete operational scenario rather than abstract slideware promises.
4. **Protect expert ergonomics**: when evaluating in-app help or tooltips proposed during prep, separate **domain jargon the practitioner already knows** (never clutter time-pressured pro screens with beginner `?` badges) from **proprietary formulas and statistical thresholds** (where a subtle `i` method/threshold indicator builds trust).

## Workflow

Read [references/playbook-template.md](references/playbook-template.md) for the full output structure, stakeholder table, UI audit checklist, and objection matrix.

### 1. Ground in the real product & audience

Before writing any coaching or pitch copy:

- **Identify the meeting context**: target organization, attendees and roles (decision-maker, daily operator/champion, budget/executive sponsor, specialist), date/format, and whether real client data is loaded.
- **Audit the live product UI**: inspect the frontend routes, main components, alert/metric labels, status badges, color encodings, and backend rule/copy generators. Inventory every domain term, abbreviation, formula, and workflow transition visible on screen.
- **Check existing domain references**: read any repo-local domain skills, docs, or knowledge notes covering industry benchmarks, regulations, and incumbent tools.

### 2. Consult an independent read-only Domain Practitioner & Buyer Critic

Never guess how practitioners think, what regulations constrain them, or what objections they will raise. Spawn a **strictly read-only subagent** (`model: inherit`, `EnableWriteTools: false` via `define_subagent` + `invoke_subagent`, or reuse a repo-local domain reviewer agent if one already exists):

- **Ecosystem & constraints**: map who sits where during real operations, who touches each screen, who is the true adoption gatekeeper, and what industry/regulatory rules constrain live usage.
- **Jargon-to-action decoding**: translate every domain term, code, and threshold appearing in the UI into (a) what it looks like in real life, (b) why it matters economically or operationally, and (c) what concrete decision it triggers.
- **Workflow proof**: explain *why* human-in-the-loop checkpoints, restricted views, or handoffs exist using a concrete scenario that changes a real outcome.
- **Onboarding & help UX verdict**: evaluate any requested tooltips, help menus, or demo overlays with `SHIP / REVISE / BLOCK` so beginner training aids never undermine expert credibility.
- **Adversarial objections**: generate the 5–6 sharpest objections the actual attendees will raise (incumbent overlap, cleanup fatigue, latency/accuracy, *"what does it see that my eye doesn't?"*, portability/cost) and craft honest, non-defensive builder responses.

### 3. Assemble the Sales & Domain Enablement Playbook

Write a clean, scannable Markdown artifact (`prep-pitch-<target>.md` or equivalent) following [references/playbook-template.md](references/playbook-template.md):

1. **30-Second Product Arc**: one concise end-to-end flow diagram (Mermaid) linking preparation → live operation → handoff → review → specialist value, positioned as a complement to entrenched incumbents rather than a risky rip-and-replace.
2. **Stakeholder, Role & Compliance Map**: who uses which screen, their attention budget, and hard legal/operational boundaries.
3. **Live UI Domain Dictionary**: every domain term, abbreviation, badge color, and formula found in the actual UI, decoded into plain operational language.
4. **Screen-by-Screen & Widget-by-Widget Walkthrough**: top-to-bottom guide of the primary demo screens explaining what the operator sees, what each control does, and the real-world moment it serves.
5. **Timed Demo Script (8–12 min)**: exact route sequence anchored on the buyer's own real data, engineered to trigger an early recognition moment (*"I remember that exact case!"*).
6. **Objection Playbook & Co-Design Closing Questions**: the 5–6 toughest questions + ready responses, plus 2–3 closing questions that convert the meeting from a pitch into collaborative calibration.

### 4. Offer live sparring or targeted polish

Present a concise pointer to the playbook, highlight any immediate UX/demo-readiness decisions (such as disabling beginner tooltips on pro screens or adding a subtle methodology badge), and offer two focused next steps:

- **5-minute live roleplay sparring**: play the toughest buyer and operator personas in chat to drill the presenter on objections before the meeting.
- **Targeted pre-demo UX polish**: implement only high-leverage credibility upgrades (e.g., opt-in glossary toggle in settings, methodology tooltips on proprietary metrics, or fixing confusing labels spotted during Step 1).
- **iPad EPUB export**: optionally hand off the finalized playbook to **`publish-an-epub`** to produce an illustrated Ligne Claire Apple Books edition for offline study.
