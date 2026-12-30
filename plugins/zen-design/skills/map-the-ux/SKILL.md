---
name: map-the-ux
description: Use when invoked via /map-the-ux, when structuring a new app or major product expansion into screens, routes, and user flows, when deciding which capabilities belong in live/operational vs. review/exploratory surfaces, or when preventing feature sprawl before generating UI mockups with pitch-me-ui.
---

# Map the UX (`/map-the-ux`)

Design a compact, non-redundant screen architecture and cross-screen workflow **before** mocking up layouts or writing UI code. Every screen earns its route from a real actor, operating moment, and attention budget — never from backend modules or a brainstormed feature list.

## When to skip

Skip this workflow when working inside a single settled screen (use `pitch-me-ui` for layout variants or `review-ui` for polish audits).

## Workflow

### 1. Map real actors × operating moments

Before naming a single screen, inventory who holds the device across the full real-world cycle (e.g., preparation → time-pressured live operation → quick transition/handoff → deep review → specialist deep-dive):

- **Actor & device**: role, physical context, and screen size/distance.
- **Attention & time budget**: `< 5 s` glance, `1–3 min` transition window, or focused `20+ min` desk session.
- **Decision or artifact produced**: the concrete action or output that ends the session.

**Hard Time-Budget Separation Rule:** Never place open-ended chat prompts, multi-step configuration, raw telemetry tables, or exploratory tools onto `< 5 s` operational surfaces. Keep time-critical views pre-computed, read-only or single-tap, and strictly isolated from deep-work screens.

### 2. Draft a minimal screen map (Hub + 3–6 surfaces)

Read [references/ux-architecture-checklist.md](references/ux-architecture-checklist.md) for the anti-sprawl rules, agentic/AI workspace rules, and output contract.

Assign **one clear job per route**:

- **Lightweight Hub / Library** (`/items`, `/projects`, `/sessions`): entity management, collections/comparisons, rosters/metadata, imports, batch queues, and usage/cost status — keeps operational screens uncluttered.
- **3–6 specialized screens**, each defined by:
  - Route & clear domain name (respect user agency — e.g. name an AI workbench *"Scouting Assistant"* or *"Analysis Studio"*, never a title that claims to replace the human expert).
  - Primary actor, operating moment, and time budget.
  - Concrete layout skeleton (zones and primary controls).
  - Explicit **Do-Not-Include boundary** (what is forbidden on this screen).

Merge overlapping tabs, cut widgets that duplicate physical displays or adjacent screens, and defer specialist deep-dives while locking their shared data contract upfront.

### 3. Design the closed cross-screen flow (Zero Silos)

Draw a concise ASCII or Mermaid flow diagram showing how artifacts, selections, baselines, and evidence move across screens without dead ends:

- **Closed operational loop**: preparation outputs (baselines, priors, checklists) automatically feed live/operational views; operational events feed review; review audits feed the next preparation cycle.
- **Zero Dead Pixels (Click-to-Evidence) & Show, Don't Tell**: every summary metric, chart element, table cell, or AI-generated visual on an analytical screen must deep-link directly to its underlying source records or media in the inspection screen, and operational screens must encode thresholds, state, and spatial context directly on the primary visual (`../show-dont-tell/references/rubric.md`) rather than allocating screen zones to explanatory prose cards.
- **Shared data contract**: state what lives in the core local/relational store vs. bulk/archive storage so deferred specialist screens plug in later without schema rewrites.

### 4. Stress-test with an independent read-only critique

For multi-screen products or high-stakes domain apps, never ship the first map unchallenged. Spawn **1–2 strictly read-only reviewers in parallel** (`define_subagent` with `EnableWriteTools: false` + `invoke_subagent`, `model: inherit`, or an isolated read-only subagent on other harnesses):

- **Domain / real-world operator critic** *(reuse the project's domain reviewer if one exists, or cast one dynamically)*: audits time-pressure realism, incumbent table stakes, trust/provenance gaps, and features to cut (`SHIP / REVISE / BLOCK`).
- **UX / systems architect critic** *(optional when architecture has AI/agentic or complex data flows)*: audits anti-sprawl, deterministic computation vs. synthesis separation, and cross-screen state consistency.

Apply every `BLOCK` / `P0` cut directly to the screen map before presenting the final architecture.

### 5. Lock the blueprint and hand off

Present the finalized **Actors × Moments table**, **Screen Map**, **Cross-Screen Flow diagram**, **Hard Cuts / Deferred Scope**, and **Execution Sequence**. Once approved:

- Hand off key screens to **`pitch-me-ui`** for multi-variant visual exploration (paired with **`show-dont-tell`** and **`reduce-cognitive-load`**).
- Hand off implemented views to **`review-ui`** for platform-split craft audits.
