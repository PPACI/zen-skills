# Playbook template & checklists

Use this structure when assembling the Sales & Domain Enablement Playbook in Step 3. Adapt section titles and language to the user's conversation language, while quoting UI labels verbatim as they appear in the product.

---

## 1. Opening posture & 30-second product arc

- **Presenter posture callout**: one bold reminder of the builder's authentic role and a 2-sentence opening line that earns immediate respect from domain experts.
- **End-to-end value loop (Mermaid `flowchart LR`)**: show how data and decisions flow across the buyer's real calendar/cycle (e.g. Preparation → Live Operation → Handoff → Post-Event Review → Specialist Follow-up), highlighting compliance or attention boundaries on edges.
- **Incumbent positioning**: one crisp sentence framing what the product does where incumbent tools are blind (e.g. zero-manual-entry live signal, cross-cycle comparison, or automated evidence clipping) without triggering defensive turf wars.

---

## 2. Stakeholder, role & compliance map

| Stakeholder / Persona | Physical / operational context | Core job & time budget | Primary product screen | Adoption lever |
| --- | --- | --- | --- | --- |
| Decision-maker | High-pressure live environment | `< 5 s` glance or `30 s` window | Isolated operational view | Clarity, zero distraction, trust |
| Daily operator (Champion) | Back-office / control booth | Continuous monitoring & verification | Control / workbench screen | Time saved, zero cleanup fatigue |
| Specialist | Post-event desk analysis | Deep `20+ min` investigation | Specialist analytics view | Objective metrics, exportability |
| Executive / Sponsor | Oversight / budget | Quarterly / per-unit ROI | Hub & cost/coverage summary | Differentiation, predictable unit cost |

Include a short **Allowed vs. Forbidden (Compliance & Ergonomics)** block explaining:
- Official/regulated tools the product **never replaces**.
- Hard legal, safety, or organizational restrictions (and how the product enforces them technically, e.g. server-side isolation or role gating).
- Why those constraints are actually a **selling point** rather than a limitation.

---

## 3. Verbatim UI domain dictionary

Every term in this section MUST trace directly to a real label, metric, alert, badge, or code found during the Step 1 codebase audit.

- **Spatial / structural mental model** (when applicable): simple ASCII diagram of zones, states, or lifecycle stages.
- **Verbatim screen phrases decoded**: for each complex phrase or metric card shown on screen (e.g. `"Out-of-system → Zone X · 10/22 · 45 %"`), give:
  1. Plain-language meaning of the situation.
  2. How the ratio/metric is read.
  3. The exact operational instruction a practitioner gives because of it.
- **Badge, color & code legend**: explicitly decode status pills, color borders (e.g. self-inflicted error vs. external event), and industry shorthand codes visible in lists or timelines.

---

## 4. Screen-by-screen & widget-by-widget walkthrough

### Primary operational screens (deep top-to-bottom breakdown)
For each primary screen shown during the demo, walk top-to-bottom through every visible strip/card:
- **Exact widget name** (verbatim from UI).
- **What the operator sees and clicks**.
- **Guardrails worth calling out** (sample-size locks, manual override shortcuts, undo safety, human verification before push).
- **Concrete scenario**: one 3-line story showing how a workflow (e.g., quick verification drawer → push to isolated view) changes a real decision under time pressure.

### Supporting screens (1-row executive pitch table)
| Screen | Who uses it | When | 1-sentence value pitch |
| --- | --- | --- | --- |

---

## 5. Help, onboarding & tooltip UX audit rules

Whenever the presenter asks to add `?` tooltips, glossaries, or beginner guides into the product:

| Layer | Verdict | Rule |
| --- | --- | --- |
| **Domain jargon tooltips on time-pressured pro screens** | `BLOCK` | Never explain basic industry vocabulary on live/operational screens; it signals "built by outsiders" and hurts `< 3 s` scannability. |
| **Methodology & threshold `i` badges on proprietary metrics** | `SHIP` (review/analytics screens only) | Experts know their domain, not your math. Discreetly expose formula, sample-size lock, and confidence threshold on custom metrics in review/post-event views. |
| **Opt-in Glossary / Training Mode** | `REVISE` (Settings toggle, **OFF by default**) | Useful for executive sponsors, junior staff, or presenter onboarding — keep off by default and strictly excluded from live/restricted surfaces. |

---

## 6. Timed demo script (8–12 min) & objection playbook

### Demo run-of-show
| Minute | Route | Action on screen | Anchor line |
| --- | --- | --- | --- |

**Demo engineering rules:**
- Always run on the **buyer's own real data** (or closest real benchmark), never synthetic placeholder records.
- Trigger a **click-to-evidence moment** within the first 3 minutes (click a metric → open the exact underlying record/clip) so the domain expert recognizes a real event they lived through.
- Make the **daily operator** the first ally in the room; show their time savings before pitching executive value.

### Core objection archetypes to cover
Tailor all 5–6 to the exact vertical and attendees:
1. **Accuracy & AI cleanup fatigue**: *"How accurate is it? I refuse to spend hours fixing wrong tags."*
2. **Incumbent overlap / turf fear**: *"We already use [Incumbent]. Does this replace it or double my workload?"*
3. **Latency & regulatory compliance**: *"Is it fast enough to act on, and will compliance/regulators block it?"*
4. **Expert ego / signal vs. eye**: *"I already see that with my own eyes — what does software add?"*
5. **Generalization & unit economics**: *"Does it work outside our main site/environment, and what does it cost per unit?"*

### Closing co-design questions (2–3 max)
End the demo by handing the pen back to the practitioners:
1. **Cut / keep test**: *"Of the signals shown on the live view, which one would actually make you change a decision — and which one would you cut?"*
2. **First priority calibration**: *"For your next real cycle, what is the #1 signal from your prep plan you want tracked automatically?"*
