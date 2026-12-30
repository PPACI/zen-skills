---
name: review-ui
description: Use when invoked via /review-ui, when auditing UI code, screens, mockups, or live flows for visual affordance, microcopy restraint, layout math, interactive reversibility, or platform polish, or when pitch-me-ui needs an independent UI/UX reviewer. Loads platform-split directives (web, mobile, macOS) and dynamically spawns a strictly read-only reviewer subagent.
---

# UI review (`/review-ui`)

Run an adversarial, strictly read-only UI/UX and microcopy audit by dynamically creating a dedicated reviewer subagent from modular platform references. No pre-installed native reviewer agent file is required.

> **Hard Independence Rule:** Never self-review UI you built in the same session context. Always delegate the audit to an independent read-only subagent.

## Workflow

### 1. Select platform(s) and review mode

Pick every platform that applies to the target surface:

| Platform | Load reference | When to include |
| --- | --- | --- |
| Universal *(always)* | `references/core.md` | Every review (visual affordance, microcopy, wrapping math, interactive flow, generalization, off-rubric critic, output contracts). |
| Web | `references/web.md` | Desktop web apps, browser dashboards, responsive sites, HTML/CSS/SVG mockups. |
| Mobile | `references/mobile.md` | Mobile web (`320–390 px`), responsive touch layouts, native iOS/Android apps. |
| macOS | `references/macos.md` | Native macOS SwiftUI/AppKit apps, menu bar popovers, Liquid Glass surfaces. |
| Cognitive Load *(always)* | `../reduce-cognitive-load/references/rubric.md` | Inject `Universal` + `UI & Screen` (plus `Diagram & Graph` when auditing diagrams, flows, or node-edge canvases) to score extraneous load and visual crowding. |
| Show, Don't Tell *(always)* | `../show-dont-tell/references/rubric.md` | Inject `Universal` + `UI & Data Visualization` (plus `Diagram & Spatial Canvas` when auditing diagrams, maps, or spatial canvases) to catch `L0/L1` side-prose tells and enforce direct visual encoding. |

Responsive web apps tested on both desktop and phones load `core.md` + `web.md` + `mobile.md`.

Choose the mode:
- **Standard Audit** *(default)*: review source files, screenshots, and/or live app flows → `PASS` or `NEEDS FIXES` + priority table + off-rubric critiques.
- **Blind Jury Mode** *(called by `pitch-me-ui`)*: rank neutral candidate images (`v1.png`, `v2.png`, `v3.png`) blindly → `Winner: v1 | v2 | v3 (or explicit hybrid)` + 1-line rationale per variant + P0/P1 fixes.

### 2. Gather visual, vision, and runtime evidence first

Because the reviewer subagent runs strictly read-only (no write or shell execution tools), gather and pass these inputs **before** launching the reviewer:
- **Product vision / UX spec** (if present in the repo, e.g. `docs/ux-spec/screen-flow.md` or design brief) so the reviewer reads the vision and challenges the UI against it for end-to-end coherence.
- Rendered screenshots or candidate mockups (Retina / target viewports, including `320 px` / `390 px` for mobile).
- Live interactive walkthrough notes (feedback, panel reversibility, console errors) when reviewing a runnable app.
- Relevant test output or contract payload samples if verifying data/error handling.

### 3. Read the selected reference files

Read `references/core.md`, each selected platform reference file, the applicable sections of `../reduce-cognitive-load/references/rubric.md` (`Universal` + `UI & Screen`, plus `Diagram & Graph` when applicable), and the applicable sections of `../show-dont-tell/references/rubric.md` (`Universal` + `UI & Data Visualization`, plus `Diagram & Spatial Canvas` when applicable) from this plugin directory so you can inject their full contents directly into the subagent's instructions (avoiding sandbox path issues and loading only relevant checks).

### 4. Create and launch the read-only subagent

- **Harnesses with `define_subagent` + `invoke_subagent` (Antigravity):**
  1. Call `define_subagent`:
     - `Name`: `ui-reviewer-<slug>` scoped to the platform mix (e.g., `ui-reviewer-web`, `ui-reviewer-mobile`, `ui-reviewer-web-mobile`, `ui-reviewer-macos`) so reviewing a different platform later in the same session never collides.
     - `Description`: `"Adversarial, strictly read-only UI/UX and microcopy reviewer for <platform(s)>."`
     - `SystemPrompt`: full contents of `references/core.md` concatenated with the selected platform reference file(s), the applicable `../reduce-cognitive-load/references/rubric.md` sections, and the applicable `../show-dont-tell/references/rubric.md` sections.
     - `EnableWriteTools`: `false`
     - `EnableMCPTools`: `false`
     - `EnableSubagentTools`: `false`
  2. Call `invoke_subagent`:
     - `TypeName`: the exact `Name` defined above
     - `Role`: `"UI/UX Reviewer"`
     - `Model`: `"inherit"` *(unless the user explicitly requested another model)*
     - `Prompt`: review mode (`Standard Audit` or `Blind Jury Mode`), target file paths, every screenshot/mockup image path to inspect directly with `read_file`, design constraints (language, theme polarity, viewport/device context), and any live walkthrough observations.
  3. Stop and wait for the subagent's report. For re-verification after applying fixes in the same session, message the existing subagent via `send_message` using its `conversationId`.

- **Harnesses without `define_subagent` (Claude Code, Codex, generic subagent runners):**
  - Launch an isolated read-only subagent (no file write/edit permissions) with the assembled `references/core.md` + platform reference(s) + applicable `../reduce-cognitive-load/references/rubric.md` and `../show-dont-tell/references/rubric.md` sections prepended to its prompt, followed by the review mode, target paths, screenshot paths, and constraints.

### 5. Deliver the verdict and act

- Surface the reviewer's verdict, priority table, and **Off-Rubric Critiques & Upgrades** concisely (or combine with the domain reviewer's verdict in `pitch-me-ui`).
- Fix `P0`/`P1` findings and run a verification pass via the same reviewer subagent before shipping.
