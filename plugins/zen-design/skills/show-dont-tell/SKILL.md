---
name: show-dont-tell
description: Use when invoked via /show-dont-tell, when designing, refactoring, or auditing UIs, data visualizations, diagrams, maps, videos, motion explainers, simulations, illustrated guides, or product demos to replace explanatory prose, detached legends, and declarative text walls with direct visual, spatial, and diegetic proof.
---

# Show, don't tell (`/show-dont-tell`)

Replace explanatory prose, side-card narration, detached legends, and declarative text walls with **direct visual, spatial, and diegetic evidence** across four surfaces (`UI & Data Visualization`, `Diagram & Spatial Canvas`, `Video, Motion & Simulation`, `Editorial, Playbook & Pitch`). Every heuristic traces to peer-reviewed cognitive science, visualization, HCI, film, and usability literature cataloged in `references/science.md`.

> **Booth's Anti-Dogma Guardrail:** *Showing* is not a ban on words. Keep crisp `1–4` word domain labels, exact numeric values/units, legal/safety terms, concise transitions, and accessible names (`aria-label` / alt text) so visuals never collapse into cryptic mystery icons. **Show** state, comparisons, thresholds, spatial boundaries, and causal consequences visually; **tell** briefly only where words are genuinely clearer or legally required.

## 3-Step Workflow

### 1. Classify the surface(s) & run the Silent / 1-Second Glance Test

Identify every surface present in the artifact (combine sections when a screen embeds a diagram or a video shows a UI):

- **`UI & Data Visualization`**: web/mobile/desktop screens, dashboards, charts, forms, live status controls, mockups.
- **`Diagram & Spatial Canvas`**: architecture graphs, maps, courts, timelines/Gantts, spatial geometry, flowcharts.
- **`Video, Motion & Simulation`**: explainers, vertical shorts, product demos, physics/data simulations, storyboards.
- **`Editorial, Playbook & Pitch`**: illustrated guides/EPUBs, technical essays, sales/demo scripts, slideware.

Run the **Silent / 1-Second Glance Test** directly on the rendered artifact (screenshots, SVGs, or `1.0×` muted video — never from code or prompts alone):
1. Mentally cover every explanatory side card, paragraph, caption, and voiceover track.
2. Ask: *"Can a cold observer grasp the current state, comparison, threshold breach, or causal consequence in `~1–2 s`?"*
3. Load `references/rubric.md` for the active audit checklists (and `references/science.md` when citing mechanisms or justifying design tradeoffs).

### 2. Audit Tell-vs-Show Smells on the Encoding Ladder (`L0–L3`)

Classify each primary claim, state, or takeaway on the **4-Level Encoding Ladder**:

| Level | Form | Diagnostic Signal |
| --- | --- | --- |
| **`L0` Declarative Prose** | Side card, paragraph, bullet list, voiceover/caption telling the user what to conclude. | Removing the text makes the visual meaningless or leaves the real delta invisible. |
| **`L1` Detached Key / Callout** | Separate corner legend, footnote, or non-diegetic HUD box explaining symbols elsewhere. | Eyes must ping-pong between key and target (Chandler–Sweller split attention). |
| **`L2` Direct Inline Encoding** | Threshold lines, goal notches, shaded breach/target bands, direct mark labels, bullet marks, sparklines, proportional connectors. | Meaning reads in `< 1 s` in a single eye span; labels sit directly on their owner mark. |
| **`L3` Spatial & Diegetic Proof** | Physical/in-world reaction or direct manipulation right on the subject (draining gauge + stalling vehicle, pins visibly outside shaded isochrone, geometric arcs drawn at contact, live state change on canvas). | Passes the Silent Test effortlessly; observer sees cause and consequence directly and draws the conclusion themselves. |

Assign an overall rating (**`Show-First`** / **`Mixed`** / **`Tell-Heavy`**) and emit the compact scorecard block from `references/rubric.md`:
`Rating | Top Tell-Heavy Smells (Location / Timestamp) | Direct Visual / Diegetic Refactors`

### 3. Refactor Tell → Show in descending leverage order, then re-test

Apply upgrades in strict impact order — move meaning *into* the visual before polishing style:

1. **Collapse explanatory side prose into the primary visual** *(Larkin & Simon spatial indexing, Chandler & Sweller integrated annotations, Tufte direct labeling)*: delete prose cards or callouts that narrate what a chart, map, or canvas can draw directly; attach labels directly onto curves, zones, bars, or connectors.
2. **Upgrade the visual channel to match the claim** *(Cleveland & McGill, Munzner, Few)*: encode the primary comparison on the highest-accuracy preattentive channel (aligned position & length > angle/slope > area > hue/saturation). Draw target lines, qualitative bands, breach shading, goal notches, and deltas inside the mark itself.
3. **Make state and consequences diegetic or directly manipulable** *(Fagerholt & Lorentzon, Shneiderman, Hutchins–Hollan–Norman, Norman, Victor)*: narrow the Gulf of Evaluation by showing state and physical outcomes directly on the subject (motion, deformation, fill drain, highlight boundary, live preview) instead of printing a static text verdict or raw metric dump.
4. **Eliminate duo-specific echo & self-describing chrome** *(McCloud interdependence, Kalyuga–Chandler–Sweller redundancy, Mayer coherence, Morkes & Nielsen)*: ensure visual and text carry complementary jobs rather than echoing the same fact; strip format labels (`· Bar Chart`, `· Time Series`, `SVG Diagram ·`), promotional "marketese", defensive disclaimers, and system-reliability commentary.
5. **Re-run the Silent / 1-Second Glance Test + Booth's Guardrail**: verify the updated artifact communicates its core claim visually in `~1–2 s` while retaining concise domain labels (`1–4` words), exact numbers/units, and full accessibility (`aria-label` / tooltips / captions where required).

## Cross-Links & Automatic Injection

This skill is self-contained and shares its strictly read-only rubric (`references/rubric.md`) with sibling `zen-design` and `zen-agents` workflows:

- **`/review-ui`** (`../review-ui/SKILL.md`) automatically injects `Universal` + `UI & Data Visualization` (+ `Diagram & Spatial Canvas` when applicable) into its read-only UI reviewer.
- **`/review-video`** (`../review-video/SKILL.md`) automatically injects `Universal` + `Video, Motion & Simulation` (+ `Diagram & Spatial Canvas` when frames show diagrams or flows) into its read-only video critic.
- **`/pitch-me-ui`**, **`/map-the-ux`**, **`/publish-an-epub`**, **`/prep-the-pitch`**, and **`/ship-a-product`** apply it upstream during UX architecture, UI prototyping, visual plate planning, and demo design.
- **Sibling pairing with `/reduce-cognitive-load`** (`../reduce-cognitive-load/SKILL.md`): `reduce-cognitive-load` removes extraneous visual friction and crowding; `show-dont-tell` upgrades explanatory prose into direct visual, spatial, and diegetic proof.
- For full academic, HCI, visualization, narrative, and film citations, see `references/science.md`.
