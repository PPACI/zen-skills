# Cognitive Load Rubric (Read-Only Injectable)

Evaluate **extraneous cognitive load** only — never penalize *intrinsic* domain complexity that the task requires. Score lower = easier (`< 20` **Airy**, `20–35` **Clean**, `35–55` **Moderate**, `≥ 55` **Overloaded**). Inject `Universal` plus every matching surface section below.

---

## Universal Principles *(always apply)*

- **Intrinsic vs. Extraneous vs. Germane (Sweller):** Flag layout, labeling, or pacing friction that wastes working memory without aiding comprehension; preserve essential task signals.
- **Working-Memory Chunk Cap (Cowan ~4):** Any single focal region, group, toolbar, or beat should hold **≤ 4 ungrouped primary chunks** (range 3–5). Group larger sets into labeled sub-clusters or disclose progressively.
- **Critical Spacing / Crowding (Bouma; Pelli & Tillman):** Nearby flanking contours below critical spacing involuntarily pool in parafoveal/peripheral vision — fix *edge-to-edge gap*, not just font or icon size.
- **Gestalt Grouping & Boundary Clarity (Proximity; Common Region; Good Continuation):** Elements inside a shared border read as owned together (overriding proximity). Never let unrelated items hug a container border or sit closer to a non-owner anchor than their own.
- **Data-Ink Ratio (Tufte):** Every visible pixel, border, gridline, pill, badge, or word must encode meaning or clear structural anchoring. Cut ornamental noise before adding emphasis.

---

## UI & Screen Checks

Apply to web/mobile/desktop interfaces, dashboards, slides, forms, and mockups.

| Check | Pass Bar | Extraneous Load Trigger |
| --- | --- | --- |
| **Simultaneous Focal Points** | `1` unmistakable primary focal anchor per viewport + `≤ 2` secondary zones. | Multiple competing hero metrics, banners, or loud accents fighting for first glance. |
| **Hick-Hyman Action Budget** | `1` primary CTA per view/card; `≤ 4` sibling actions in a local toolbar group (overflow menu for rare actions). | Flat rows of 7+ equal-weight buttons, duplicated controls across sidebar + canvas. |
| **Visual Hierarchy Contrast** | Clear 3-tier scale (title / body / quiet meta) via size, weight, and neutral tone — minimal accent colors. | Uniform font weight/color across labels and values, forcing slow serial reading. |
| **Microcopy Restraint** | Every word earns its space; zero self-describing format labels, hedging, reassuring fluff, or internal jargon. | Explanatory side cards repeating what a chart already shows; redundant counts/units. |
| **Proximity & Common Region** | Tighter gap *within* a group than *between* groups (≥ 1.5–2× ratio); quiet borders or flat surface shifts. | Nested heavy boxes inside boxes ("border soup") or equal uniform spacing breaking grouping. |
| **Form & Control Density** | Progressive disclosure for advanced/rare fields; related inputs grouped into ≤ 4-field chunks. | Unchunked walls of 10+ visible inputs, toggles, or filter chips above the fold. |
| **Whitespace Floor** | Comfortable open breathing room (~35–60% open surface on content/dashboard views depending on task). | Edge-to-edge packed cards with tight gutters causing visual fatigue and mis-clicks. |
| **Table / Card Scanability** | Right-aligned tabular numerals, left-aligned text, single value per cell, clear row rhythm, generous padding. | Centered numbers, multi-metric jammed cells, truncated critical identifiers, zebra-stripe clutter. |

---

## Diagram & Graph Checks

Apply to architecture diagrams, flowcharts, dependency graphs, UML, and orthogonal or curved node-edge canvases.

> **Calibration note:** Pixel thresholds below map peer-reviewed perception/graph mechanisms onto standard diagram scales (`1.0×` zoom ≈ `11–14 px/em`, `1.5–2.0 px` strokes, `48–54 px` node height, `20 px` label height). Scale proportionally when zoomed or exporting at higher DPR.

### Quantitative Thresholds

| Metric | Weight | Target (Airy–Clean) | Violation / Ceiling |
| --- | --- | --- | --- |
| **Edge Crowding (Parallel Gap)** | `22` | Parallel non-endpoint wires separated **≥ 26 px** (comfortable corridor); p10 **≥ 18–20 px**. | **< 18 px** severe crowding (`≤ 5%` small / `≤ 10%` med / `≤ 18%` large); min `< 12–14 px` small/med or `< 10 px` large. |
| **Weighted Crossings** | `20` | `0` collinear overlaps; `90°` orthogonal crossings (`1.0×`). | Angle penalty `1 + 1.5 × (1 − sin θ)²` (`1.38×` at `60°`, `2.13×` at `30°`, `3.0×` collinear). Hotspot `max_crossings_on_edge`: `≤ 1` small / `≤ 2` med / `≤ 5` large. |
| **Node & Border Clearance** | `14` | Non-endpoint edge-to-node **≥ 18 px** (hard floor **16 px**); parallel gap to group border **≥ 10 px**. | Border hugging **< 10 px** (parallel run triggers Gestalt enclosure ambiguity; perpendicular crossings exempt). |
| **Bends, Detours & Micro-Jogs** | `12` | `≤ 2.2` bends/edge small (`≤ 2.8` med, `≤ 3.5` large); detour ratio `≤ 1.08×` ideal. | Interior orthogonal micro-jogs **< 24 px** (`≤ 1` small / `≤ 3` med / `≤ 8` large); staircase routing. |
| **Label Association** | `12` | Pill sits centered on owner wire, clearly farther from every non-owner; `0` border straddles. | `d_non_owner < d_owner + 8 px` ambiguity; leader line `> 28 px`; pill-to-pill gap `< 14 px`. |
| **Hub Port Crowding** | `8` | Port pitch **≥ 18 px**; **≤ 4 ports per node face** (Cowan chunk cap). | Port pitch `< 14 px` (`≤ 11–12 px` only as extreme large-graph floor) or `> 4` edges packed on one face. |
| **Density & Balance** | `7` | Practical diagram ergonomics: ~40–50% occupied / 50–60% whitespace (node+label ink window `22–45%`, leaving `55–78%` open whitespace); balanced 2×2 quadrants (skew `≤ 1.35`). | `> 70%` ink triggers overload; `< 35%` total occupancy (or `< 14%` node+label ink) breaks Gestalt proximity; heavily skewed clump in one corner. |
| **Compactness vs. Sprawl** | `5` | Aspect ratio `[1.10, 1.90]`; canvas/leaf-area expansion `[3.0, 9.0]`. | Extreme skinny ribbons (`> 1.90` or `< 1.10`) or bloated empty canvas forcing constant zoom/pan. |

*(Weights sum to `100.0`. Each sub-metric normalizes to `[0.0, 1.0]`, giving `cli_score ∈ [0, 100]`.)*

### Composite `cli_score` Bands & Fixture Ceilings

| Tier | Target | CI / Review Ceiling |
| --- | --- | --- |
| **Small** (`N ≤ 12, E ≤ 18`) | `< 20` (**Airy**) | `≤ 25` |
| **Medium** (`13 ≤ N ≤ 28`) | `< 30` (**Clean**) | `≤ 36` |
| **Large Compound** (`N > 28`) | `< 38` (**Clean–Low Mod**) | `≤ 48` |

General bands: **`< 20` Airy · `20–35` Clean · `35–55` Moderate · `≥ 55` Overloaded**.

*(When routing/layout optimization can run: keep parallel `< 18 px` penalty higher than 2 orthogonal bends so routes spread into multi-lane corridors instead of hugging a shared centerline; mask shared-endpoint port neighborhoods `≤ 20 px` out of `edge_crowding` to avoid double-counting.)*

- **Identical sibling label repetition:** Flag **4+ identical fan-in/sibling labels** clustered around one hub (e.g., repeated `deploy.yml` pills on adjacent spokes) as extraneous clutter even when wires are geometrically separated — consolidate or bias to uncongested source segments.

---

## Video & Motion Checks

Apply to explainers, demos, screen captures, concept clips, shorts, and animated diagrams (Mayer multimedia principles).

| Check | Pass Bar | Extraneous Load Trigger |
| --- | --- | --- |
| **Simultaneous Competing Elements (Coherence)** | **≤ 2–3 active focal elements per beat**; cut decorative particles, filler motion, or off-topic B-roll. | Simultaneous animated chart + moving cursor + scrolling ticker + popping badges + dense subtitle wall. |
| **Narration / Caption Redundancy** | Visuals *show* structure/state while voiceover *explains* meaning; on narrated clips, concise synced captions aid muted viewing without adding competing side text. | Long prose paragraphs on screen echoing spoken words verbatim while viewers also inspect an active diagram. |
| **Spatial Contiguity** | Labels, callouts, and metric badges attach directly beside the object or curve they describe. | Detached legends in an opposite corner forcing eyes to ping-pong between key and target. |
| **Temporal Contiguity & Settle Hold** | Audio cue fires simultaneously with visual highlight; after a transition or complex reveal, hold **≥ 1.0–1.5 s** (or `max(1.5, wordCount × 0.35 + 0.8) s` for readable text) so working memory settles. | Narration referencing a state before/after it vanishes, or rapid cuts clearing a diagram before eyes finish reading. |
| **Eye-Trace Continuity Across Cuts** | Place the incoming cut's focal anchor near the outgoing cut's final fixation point (minimal saccade jump). | Hard-cutting focal subjects from top-left to bottom-right to top-right inside rapid beats. |
| **Signaling & Progressive Reveal** | Highlight the single active node/edge/metric while dimming inactive context; build diagrams step-by-step instead of flashing the full graph at Frame 0. | Flashing a 20-node diagram at full opacity with zero spotlighting or entry sequence. |
| **Feed-Size Legibility** | Diagrams and key labels remain unambiguous when downscaled to typical mobile/feed preview size (e.g., `~384 px` wide for `16:9` feed cards). | Hairline strokes, sub-floor text, or `< 18 px` parallel wires collapsing into blur on feed playback. |

---

## Compact Output Block

Emit this concise block whenever reporting a cognitive-load audit (inline or appended inside `/review-ui` / `/review-video` verdicts):

```markdown
**Cognitive Load:** `<score or est. range>/100 — <Airy | Clean | Moderate | Overloaded>`

| CLI Band | Top 3 Extraneous Load Drivers | Concrete Subtraction / Spacing Fixes |
| --- | --- | --- |
| `<Airy / Clean / Moderate / Overloaded>` | 1. `<driver + location/timestamp>`<br>2. `<driver + location/timestamp>`<br>3. `<driver + location/timestamp>` | 1. `<remove/disclose/widen fix>`<br>2. `<remove/disclose/widen fix>`<br>3. `<remove/disclose/widen fix>` |
```

*(If fewer than 3 drivers exist, list only verified drivers; if Airy with zero actionable friction, write `None — maintain current spacing and hierarchy`.)*
