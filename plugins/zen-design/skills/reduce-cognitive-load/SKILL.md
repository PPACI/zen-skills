---
name: reduce-cognitive-load
description: Use when invoked via /reduce-cognitive-load, when auditing or reducing extraneous cognitive load, visual crowding, clutter, or comprehension friction across UIs, screens, dashboards, slides, architecture diagrams, node-edge graphs, or videos/motion clips. Scores load 0–100 from peer-reviewed perception science and prioritizes highest-ROI subtractions and spacing fixes.
---

# Reduce cognitive load (`/reduce-cognitive-load`)

Audit and lower **extraneous cognitive load** across any visual surface (`UI/Screen`, `Diagram/Graph`, `Video/Motion`) without stripping essential meaning. Every threshold and fix traces to peer-reviewed cognitive, perceptual, and multimedia research summarized in `references/science.md`.

> **Anti-Bloat Rule:** Never delete *intrinsic* information required for the user's task, and never dumb down real domain complexity. Only remove *extraneous* friction (crowding, redundant chrome, split attention, competing signals, ambiguous labels) and sharpen *germane* structure (hierarchy, grouping, continuity, progressive disclosure).

## 3-Step Workflow

### 1. Classify the surface(s)

Identify every surface present in the artifact (mix sections when a screen embeds a diagram or a video shows a UI/graph):

- **`UI/Screen`**: web/mobile/desktop apps, dashboards, forms, tables, slides, mockups.
- **`Diagram/Graph`**: architecture diagrams, flowcharts, dependency graphs, orthogonal or curved node-edge layouts, compound containers.
- **`Video/Motion`**: explainers, product demos, screen captures, concept clips, shorts, narrated or mute-first animations.

Load `references/rubric.md` for the active audit sections (and `references/science.md` when citing mechanisms or justifying engineering tradeoffs).

### 2. Quantify extraneous load (`0–100`, lower = easier)

Inspect the rendered artifact directly (screenshots, SVGs/geometry, or `1.0×` video + keyframes) — never score from prompts or source prose alone.

1. Run the **Universal Principles** plus every matching domain checklist in `references/rubric.md`.
2. Assign or compute a **Cognitive Load Index (`cli_score`, `0–100`, lower = easier)**:
   - For **Diagrams/Graphs** with measurable geometry, compute the weighted 8-metric composite from `references/rubric.md`.
   - For **UIs/Screens** and **Videos/Motion**, estimate the `0–100` band from observed rubric violations (deducting/adding proportionally by severity and frequency) — clearly label qualitative estimates as `est.` rather than fabricated telemetry.
3. Read the **Cognitive Load Band**:

| Score | Band | Meaning |
| --- | --- | --- |
| `< 20` | **Airy** | Immediate comprehension; zero crowding or competing focal noise. |
| `20–35` | **Clean** | Balanced information density; minor polish headroom only. |
| `35–55` | **Moderate** | Noticeable friction, crowding, or split attention; target top drivers before shipping. |
| `≥ 55` | **Overloaded** | Working memory saturated; users stall, mis-trace, or miss the message. Fix before shipping. |

4. Emit the compact scorecard block from `references/rubric.md`:
   `CLI Band | Top 3 Extraneous Load Drivers | Concrete Subtraction/Spacing Fixes`

### 3. Apply highest-ROI reductions first, then re-measure

Execute changes strictly in descending ROI order — subtract and separate *before* styling:

1. **Eliminate redundant chrome & noise** (Tufte data-ink ratio, Mayer coherence): cut duplicate labels, self-describing titles, defensive microcopy, decorative borders/fills, and unrequested animations.
2. **Disclose progressively** (Hick-Hyman choice load, Cowan ~4-chunk cap): collapse secondary controls, metadata, and details behind clean triggers; keep at most `≤ 4` primary chunks or actions per visual region.
3. **Widen spacing & corridors past crowding threshold** (Bouma/Pelli critical spacing, Palmer common region): push parallel lines, ports, cards, and borders past crowding floors so flanking items stop pooling perceptually.
4. **Restore continuity & spatial/temporal contiguity** (Ware good continuation, Huang crossing angles, Mayer contiguity): cut crossings and acute angles first, eliminate detours/micro-jogs, keep labels closer to their owner than any neighbor, and place related visual/text signals together.
5. **Separate competing signals in time or space** (Mayer segmenting & redundancy): give one clear focal beat at a time, hold complex reveals to settle, minimize eye-trace saccade jumps across cuts, and complement (never echo verbatim) narration with visuals.
6. **Re-measure**: re-inspect the updated artifact on the same rubric and report `before → after` band (and exact `Δcli` when measurable geometry exists).

## Cross-Links & Automatic Injection

This skill is self-contained and shares its strictly read-only rubric (`references/rubric.md`) with sibling `zen-design` reviewers:

- **`/review-ui`** (`../review-ui/SKILL.md`) automatically loads `Universal` + `UI & Screen` (+ `Diagram & Graph` when auditing diagrams, flows, or node-edge canvases) into its read-only UI reviewer.
- **`/review-video`** (`../review-video/SKILL.md`) automatically loads `Universal` + `Video & Motion` (+ `Diagram & Graph` when frames display diagrams or flows) into its read-only video critic.
- **Sibling pairing with `/show-dont-tell`** (`../show-dont-tell/SKILL.md`): `reduce-cognitive-load` cuts extraneous visual crowding and friction; `show-dont-tell` replaces explanatory side prose and detached keys with direct visual, spatial, and diegetic proof.
- For deep citations and exact geometric/weighting provenance, see `references/science.md`.
