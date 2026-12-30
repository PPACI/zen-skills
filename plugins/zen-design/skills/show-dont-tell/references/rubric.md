# Show, Don't Tell Rubric (Read-Only Injectable)

Evaluate whether the artifact **proves state, comparisons, thresholds, and consequences directly through visual, spatial, or diegetic encoding** instead of narrating them in prose, detached keys, or declarative text walls. Rate **`Show-First`** (dominant `L2–L3`), **`Mixed`** (key claims still `L0–L1`), or **`Tell-Heavy`** (core meaning trapped in `L0` prose). Inject `Universal` plus every matching surface section below.

---

## Universal Principles *(always apply)*

- **4-Level Encoding Ladder (`L0 → L3`):** Push every primary claim upward from **`L0` Declarative Prose** (side cards, bullet summaries, text verdicts) and **`L1` Detached Key / Callout** (corner legends, footnotes, non-diegetic HUDs) to **`L2` Direct Inline Encoding** (on-mark labels, threshold lines, notches, shaded bands, proportional geometry) or **`L3` Spatial & Diegetic Proof** (in-world physical consequences or direct live state manipulation).
- **Silent / 1-Second Glance Test (Hitchcock; Mackendrick; Bertin):** Cover explanatory side text, captions, and voiceover. A cold observer must still grasp what is happening, which option wins or breaches, and why within `~1–2 s` via preattentive visual channels (`< 250 ms` pop-out).
- **Interdependent, Never Duo-Specific (McCloud; Kalyuga–Chandler–Sweller; Mayer):** Visuals and words must do *complementary* jobs (visual shows structure/delta/consequence; crisp label names the entity or takeaway). Flag **duo-specific redundancy** where text repeats verbatim what the graphic already displays — it actively hurts expert comprehension.
- **Implicit Trust & Zero Marketese (Morkes & Nielsen):** Show concrete, inspectable evidence instead of boasting, reassuring, or narrating system reliability (`"AI-verified"`, `"Calculations verified"`, `"100% accurate"`, promotional hype, or defensive disclaimers). Objective evidence beats self-praise.
- **Booth's Guardrail (Anti-Cryptic Rule):** Never delete concise `1–4` word domain labels, exact numbers/units, legal/safety terms, or accessible names (`aria-label`, captions for deaf/muted viewers). Showing replaces *explanatory prose*, never essential identification.

---

## UI & Data Visualization Checks

Apply to web/mobile/desktop interfaces, dashboards, charts, forms, cards, and mockups.

| Check | Pass Bar (`L2–L3`) | Tell-Heavy Trigger (`L0–L1`) |
| --- | --- | --- |
| **Zero Side-Prose Explanation Cards (`P1`)** | Comparisons, breaches, targets, anomalies, and causal annotations are drawn directly inside the chart, map, timeline, or canvas. | Side prose cards, bullet lists, or callout boxes placed next to a visual to narrate what belongs inside it. |
| **Thresholds, Targets & Deltas Inline** | Reference lines, goal notches, qualitative bands (Few bullet graph), breach shading, and sparklines live inside the primary mark. | Plain bar or raw number accompanied by prose explaining *"135 g out of 150 g goal (15 g remaining)"*. |
| **Direct Labeling vs. Detached Legends** | Series names, values, and markers sit directly beside their curve, bar, or zone (zero Chandler–Sweller split-attention ping-pong). | Multi-color legend parked in a distant corner forcing repeated eye jumps back and forth. |
| **Zero Self-Describing Format Labels (`P1`)** | Titles name only the domain subject (`"Latency"`, `"Revenue"`, `"Serve Speed"`). | Titles narrating the widget's visible format (`"Latency · Time Series"`, `"Revenue · Bar Chart"`, `"Orders · Table"`, `"SVG Diagram · …"`). |
| **Direct State & Signifiers (Norman; Shneiderman)** | Controls and objects visibly display active state, constraints, and immediate reversible feedback directly on the workspace. | Text instructions telling users how to operate a widget (*"Click the button below to filter…"*) or silent state changes requiring a status sentence. |
| **Implicit Trust & Zero Reliability Copy (`P0`)** | Data speaks directly with clickable provenance/editability; zero self-justifying badges or internal confidence leaks. | Badges or text boasting reliability, hedging accuracy, or lecturing users (`"Deterministic computation…"`, `"95% confidence"`, `"100% encrypted local buffer"`). |

### Domain Tell → Show Pattern Library

Whenever a UI or visual falls into the left column (`L0–L1`), require the concrete visual upgrade on the right (`L2–L3`):

| Domain | Tell (`L0–L1` — Flag & Cut) | Show (`L2–L3` — Draw Directly) |
| --- | --- | --- |
| **Observability / SRE** | Side card: *"p99 breached the 250 ms SLO three times after deploy v4.2."* | Dashed `250 ms` SLO threshold line, red-shaded breach segments, and vertical `v4.2` deploy marker directly on the latency timeline. |
| **Finance / Trading** | Bullet note: *"Price broke above 200-day MA with stop-loss at \$142 and target \$168."* | Moving-average curve, red horizontal stop-loss line (`$142`), and shaded green take-profit band (`$168`) directly on the price canvas. |
| **Health / Nutrition** | Text next to plain bar: *"Protein reached 135 g out of 150 g goal (15 g left)."* | Goal notch at `150 g` directly on the bar, filled to `135 g`, with the `15 g` remainder hatched inside the track (Few bullet mark). |
| **Logistics / Geo Maps** | Callout beside map: *"3 deliveries fell outside the 30-min downtown zone."* | Shaded 30-min isochrone polygon directly on the map with the 3 red pins plotted visibly outside its boundary. |
| **E-commerce / Funnels** | Box: *"Biggest drop-off occurs between Shipping and Payment (−42%)."* | Proportionally scaled funnel steps with the widest narrowing gap (`−42%`) highlighted directly on the connector. |
| **Project / Schedules** | Sidebar note: *"Design review blocks API ship by 4 days."* | Dependency arrow and highlighted 4-day overlap directly on the Gantt/timeline bars. |
| **Sports / Spatial Geometry** | Side prose: *"Target zone hit 12/19, +14° drift, 24° drop angle."* | Shaded target zone on the court/field, plotted trajectories with red drift wedge outside it, and geometric angle arcs drawn right at contact. |
| **Physics / Engineering Sim** | Metric wall: *"Setup B drag coefficient 0.41 vs. 0.31 (+32% drag)."* | Live airflow/wake contrast + animated diegetic consequence (draining fuel/battery gauge, stalling vehicle, shaking stressed mount, or thermal glow). |

---

## Diagram & Spatial Canvas Checks

Apply to architecture diagrams, flowcharts, maps, spatial layouts, and node-edge canvases.

| Check | Pass Bar (`L2–L3`) | Tell-Heavy Trigger (`L0–L1`) |
| --- | --- | --- |
| **Spatial Indexing (Larkin & Simon)** | Related entities, boundaries, and cause-effect links are grouped spatially so relationships read perceptually without serial reading. | Flat node list relying on a companion paragraph or numbered footnotes to explain which component talks to which. |
| **Integrated Annotations (Chandler & Sweller)** | Short `1–4` word labels sit directly on wires, boundaries, or containers (`0` split-attention jump). | Numbered bubbles (`1`, `2`, `3`) mapped to an external prose legend below or beside the diagram. |
| **Preattentive Pop-Out (Healey & Enns)** | Primary path, bottleneck, or delta pops out in `< 250 ms` via contrast/accent while inactive context dims cleanly. | Uniform visual weight across all nodes/edges, forcing a text box to tell the viewer where to look. |
| **Geometric & Proportional Honesty** | Relative distances, flows, zones, angles, and containment reflect real system structure or data proportions. | Decorative schematic boxes whose visual layout contradicts or ignores the numbers cited in adjacent text. |

---

## Video, Motion & Simulation Checks

Apply to explainers, vertical shorts, product demos, screen captures, concept clips, and animated simulations.

| Check | Pass Bar (`L2–L3`) | Tell-Heavy Trigger (`L0–L1`) |
| --- | --- | --- |
| **Hitchcock Silent Test** | Muted at `1.0×`, a cold viewer grasps the subject, conflict/comparison, and winning outcome (`~90%` comprehension without audio). | Talking-head, static diagram, or passive tunnel where muting audio erases what is happening or which side won. |
| **Diegetic / Spatial Proof (Fagerholt & Lorentzon)** | Consequence manifests physically inside the scene (draining gauge, stalling motion, flexing/rattling part, glowing heat, highlighted UI transition). | Static declarative payoff card (`"Option B is worse"`) or raw technical metric/formula wall (`Cd`, `WAKE LOSS %`, raw logs) standing in for observable consequence. |
| **Interdependent Layer Division (McCloud; Mayer)** | Visual shows the mechanism/outcome; callout names the focal cue; voiceover/caption adds the human takeaway — zero verbatim duplication. | On-screen prose paragraphs echoing voiceover word-for-word, or subtitles narrating an obvious static label while nothing moves. |
| **Anti-Spoiler Visual Proof First** | Visual evidence unfolds cleanly before the verdict tag or payoff subtitle lands; viewers reach the conclusion from what they *saw*. | Opening or mid-roll text spoiling the answer before the visual proof runs, or assertive claims unsupported by visible divergence. |

---

## Editorial, Playbook & Pitch Checks

Apply to technical essays, illustrated books/EPUBs, documentation, and live product demos/pitches.

| Check | Pass Bar (`L2–L3`) | Tell-Heavy Trigger (`L0–L1`) |
| --- | --- | --- |
| **Visual Plate ROI** | Each diagram, Bento comparison, or inline clip replaces `≥ 2–3` paragraphs of prose (before/after mechanics, spatial map, 3-step storyboard). | Decorative clip-art or generic stock visuals sitting beside long prose explaining the same architecture in words. |
| **Concrete Sensory / Operational Proof (Chekhov)** | Claims anchor in one real scenario, real user workflow, exact before/after diff, or live screen on real data. | Abstract adjectives and slide-deck promises (*"seamless, intelligent, faster, next-generation workflow"*) without observable proof. |
| **Self-Evident Live Demo** | Demo walks the live interface or real artifact directly so the buyer recognizes their own problem in seconds. | Slide deck describing screens the presenter could show live, or beginner `?` tooltips cluttering expert operational views. |

---

## Compact Output Block

Emit this concise block whenever reporting a Show, Don't Tell audit (standalone or inline inside `/review-ui` / `/review-video` verdicts):

```markdown
**Show, Don't Tell:** `<Show-First | Mixed | Tell-Heavy>` *(dominant encoding: `L0 | L1 | L2 | L3`)*

| Rating | Top Tell-Heavy Smells (Location / Timestamp) | Direct Visual / Diegetic Refactors |
| --- | --- | --- |
| `<Show-First / Mixed / Tell-Heavy>` | 1. `<L0/L1 smell + location>`<br>2. `<L0/L1 smell + location>` | 1. `<L2/L3 inline/diegetic fix>`<br>2. `<L2/L3 inline/diegetic fix>` |
```

*(If `Show-First` with zero `L0/L1` tells, write `None — core claims are encoded directly at L2/L3`.)*
