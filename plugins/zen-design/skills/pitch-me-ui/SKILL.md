---
name: pitch-me-ui
description: Use when invoked via /pitch-me-ui, when designing or improving screens, navigation flows, visual layouts, or key UI assets (diagrams, maps, courts, cards). Generates 2–3 distinct prototype variants via image generation or rendered HTML mockups and delegates blind selection to independent read-only reviewers before implementation.
---

# Pitch me UI

Replace single-shot design guesswork with parallel prototype variants judged by independent, read-only reviewers before writing production UI code.

## When to skip

Skip this workflow for trivial copy edits, one-line CSS fixes, or changes whose exact layout is already locked.

## Workflow

### 1. Frame the decision and constraints

Write a brief design brief (5–8 lines max) before generating variants:

- **Primary user & context of use**: who views the screen, from what distance/device, and under what time pressure (e.g., 3-second glance vs. focused desktop inspection).
- **Design constraints**: theme polarity, grid system, surface/accent limits, language, and mandatory controls/states (including historical vs. live locks when applicable).
- **Decision to settle**: 1–3 concrete questions the variants must test (navigation model, visual hierarchy, information density, or art direction).

### 2. Generate 2–3 genuinely distinct variants

Vary structure, hierarchy, navigation, or art direction — never produce three near-identical color swaps.

- **Screens & navigation flows**: prefer self-contained HTML/CSS/SVG mockups rendered at crisp Retina resolution via headless browser (zero garbled text, exact typography, easy to turn directly into production code). Use image generation APIs when exploring broad visual directions quickly.
- **Bespoke visual assets** (aerial courts, maps, diagrams, icons, transparent sprites): use an image generation model anchored to a real reference frame when available. Request native alpha transparency (`RGBA PNG`) for overlaid sprites; fall back to clean vector markers rather than shipping opaque rectangular boxes.
- **Show, Don't Tell by construction** *(see `../show-dont-tell/references/rubric.md`)*: encode thresholds, target bands, deltas, active state, and spatial geometry directly inside charts, maps, and canvases (`L2–L3`) rather than parking explanatory side prose cards or detached legends next to visuals.
- Save all candidates with neutral labels (`v1.png`, `v2.png`, `v3.png`) in a scratch or `variants/` directory.

### 3. Convene an independent blind jury

Launch **at least 2 independent, read-only reviewers in parallel** (never self-judge the winner):

- **UI/UX reviewer (via `review-ui` skill)**: follow the `review-ui` skill in **Blind Jury Mode** — select the matching platform reference(s) (`web`, `mobile`, and/or `macos`) alongside `core.md` (which automatically injects `reduce-cognitive-load` and `show-dont-tell`), and dynamically create/invoke a strictly read-only UI reviewer subagent (`define_subagent` with `EnableWriteTools: false` + `invoke_subagent`, or an isolated read-only subagent on harnesses without `define_subagent`). Do not rely on a pre-installed native `ui-reviewer` agent file.
- **Domain / user reviewer**: judges real-world usefulness, domain accuracy, legibility under real task conditions, and credibility (use the project's read-only domain reviewer agent if one exists, or dynamically define an ephemeral read-only domain subagent).

Instruct every reviewer to:

1. Inspect **every candidate image directly** (`read_file` / visual inspection — never judge from filenames or prompts alone).
2. Return a **single ranked verdict**: `Winner: v1 | v2 | v3 (or explicit hybrid)` with a 1-line rationale per variant.
3. List any **P0/P1 fixes** required before implementing the winner (e.g., perspective distortion, baked-in text/artifacts, missing affordances, opaque sprite backgrounds).
4. Audit **multi-scenario generalization & widget utility**: flag overlays, labels, or defaults hardcoded to a single demo input/environment, and question high-footprint panels that duplicate context already visible to the user or fail to adapt cleanly across modes (e.g., live vs. review).

If reviewers split on the winner, prefer the domain reviewer's call on real-task clarity and the UI reviewer's call on surface/layout hygiene — or synthesize one quick hybrid and verify it.

### 4. Implement and verify interactively

- Promote the winning variant (plus approved transparent assets) into production code/assets.
- Run the app live and complete an interactive walkthrough (browser subagent or real browser) covering:
  - Immediate visible feedback on every primary action.
  - Full reversibility of dismissed panels or cards (no lost data).
  - Clear visual separation and action locks between preview/historical states and live controls.
  - Spatial stability & viewport preservation: clicking, selecting, or scrubbing an item already visible in a list, canvas, map, or timeline moves only the selection/playhead indicator without shifting the surrounding viewport under the user's cursor (except on explicit follow-live or re-center actions).
  - Zero clipping, wrapping orphans, opaque sprite boxes, or console errors at the target viewport.
- For major or multi-screen implementations, run `review-ui` (Standard Audit Mode) on the implemented views and live screenshots before shipping.
