# UX Architecture & Cross-Screen Flow Checklist

Reference rubric for `map-the-ux`. Load this when drafting or stress-testing a multi-screen product architecture.

## 1. Anti-Sprawl & Screen Hygiene Rules

| Anti-pattern | Symptom | Fix |
| --- | --- | --- |
| **Org-chart / backend navigation** | One tab per API endpoint, database table, or ML model. | Group by **actor × operating moment** so one task completes in one surface. |
| **Chatbox on a live console** | Conversational prompt input or freeform LLM output inside a time-pressured view. | Ban chat from `< 5 s` and short transition windows; replace with pre-computed deterministic cards + 1-tap actions. |
| **Mirroring physical reality** | Giant redundant readouts duplicating a wall display, scoreboard, or hardware gauge already in front of the user. | Shrink the redundant header and spend viewport area on non-obvious context (upcoming states, deltas vs. baseline, anomalies). |
| **Dead-end dashboards** | Summary charts, scores, or AI summaries that cannot be clicked to inspect the exact underlying records or clips. | Enforce **Zero Dead Pixels**: every aggregated number, bar, or cell opens its exact filtered evidence list. |
| **Prose-explained visuals (`L0` Tells)** | Dedicated side panels or summary callout boxes narrating thresholds, anomalies, or spatial findings already belonging on a chart or canvas. | Apply **`show-dont-tell`**: encode reference bands, deltas, and spatial boundaries directly inside the primary visual and cut the side prose zone. |
| **Fake / placeholder controls** | Dead filter pills, hardcoded demo fallbacks, or static annotations left in production screens. | Cut unbacked controls immediately; a smaller honest surface always beats a rich-looking fake one. |
| **Single-item trap** | Architecture assumes one file, one session, or one hardcoded pair of entities. | Model multi-item collections, rosters/catalogs, and cross-session baselines in the Hub from day one. |

## 2. Rules for AI / Agentic Workspaces (Generative UI)

When one of the screens is an interactive AI analysis or generative-UI studio:

1. **Deterministic computation vs. synthesis**: never dump raw bulk CSVs/logs into a prompt and ask the model to compute aggregates. Expose typed, deterministic query tools returning immutable `result_id` handles, sample sizes (`n`), uncertainty/confidence bounds, and source item IDs.
2. **Data-by-Reference provenance**: bind generated prose citations and visual specs to tool `result_id`s hydrated server-side, paired with an inspectable *"View proof"* drawer (exact query, filters, sample size, source links).
3. **Constrained visual grammar**: compose dynamic canvases from a fixed catalog of 4–8 verified domain UI primitives (charts, matrices, spatial layers, comparison tables, evidence strips) rather than raw model-generated HTML/CSS/SVG.
4. **Respect user agency in naming**: position the screen as an assistant, workbench, or studio — never as a replacement for the human decision-maker.
5. **Preserve offline & degraded modes**: operational screens must remain usable without network/LLM availability; isolate remote AI synthesis to explicit async or exploratory surfaces.

## 3. Standard Blueprint Output Contract

Deliver the architecture in this exact scannable sequence:

1. **Actors × Moments Matrix**: `Stage | Primary Actor | Device & Time Budget | Screen | Output / Decision`
2. **Screen Map (Hub + 3–6 Screens)**: `Route | Screen Name | Actor & Moment | Concrete Layout Skeleton | Explicitly Excluded`
3. **Cross-Screen Flow Diagram**: clean ASCII or Mermaid graph showing how baselines/priors, live events, evidence links, and exports circulate across screens.
4. **Hard Cuts & Guardrails**: what was explicitly killed, merged, or deferred (and the shared data contract allowing deferred screens to plug in cleanly later).
5. **Recommended Next Step**: which screen or foundation slice to build or prototype first (e.g., hand off screen X to `pitch-me-ui`).
