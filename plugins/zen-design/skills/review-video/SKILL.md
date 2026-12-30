---
name: review-video
description: Use when invoked via /review-video, when auditing rendered videos, motion-graphics clips, product demos, screen captures, or vertical shorts for visual polish, pacing, cadence stutter, audio loudness, safe-zone collisions, or pairwise A/B selection. Runs deterministic ffprobe/ffmpeg telemetry and dynamically spawns a strictly read-only adversarial video critic subagent.
---

# Video review (`/review-video`)

Run an adversarial, strictly read-only video audit by combining deterministic `ffprobe`/`ffmpeg` telemetry (`scripts/inspect_video.py`) with a dynamically spawned read-only critic subagent. No pre-installed native reviewer agent file is required.

> **Hard Independence Rule:** Builders may run `scripts/inspect_video.py` during iteration for quick self-telemetry, **but final QA sign-off (`/review-video`) ALWAYS requires launching an independent, strictly read-only reviewer subagent.** Never self-review or declare your own render `SHIP`.

---

## Workflow

### 1. Gather the brief and select profile(s)

Identify:
- **Target video path(s)** (`.mp4`, `.mov`, `.webm`) — one video for **Standard Audit**, or two videos (`A` and `B`) for **Pairwise A/B Review**. If the target lives on remote storage (e.g. cloud drive), download a local copy in the parent first and delete the temp file when finished.
- **Format profile(s)** to load into the reviewer:

| Profile | Load reference | When to include |
| --- | --- | --- |
| Core *(always)* | `references/core.md` | Every video review (human-first `1.0x` viewing, cadence/audio/compositing telemetry gates, built-in 6-axis **Default General QA Rubric**, adversarial verification, off-rubric critic, A/B order-swap, output contract). |
| Vertical `9:16` | `references/vertical-9x16.md` | Vertical mobile shorts (`9:16`, e.g. `1080×1920`, `1440×2560`, Reels/Shorts/TikTok): universal `19.5:9` / `20:9` safe zones, phone HUD previews, full-frame edge audit, hook/tail RMS checks. |
| Cognitive Load *(always)* | `../reduce-cognitive-load/references/rubric.md` | Inject `Universal` + `Video & Motion` (plus `Diagram & Graph` when frames display diagrams or flows) to audit Mayer multimedia load, pacing/settle holds, eye-trace continuity, and visual crowding. |
| Show, Don't Tell *(always)* | `../show-dont-tell/references/rubric.md` | Inject `Universal` + `Video, Motion & Simulation` (plus `Diagram & Spatial Canvas` when frames display diagrams or flows) to enforce the Silent Test, diegetic/spatial proof over declarative text walls, and interdependent visual/audio layering. |
| Project / Format Rubric *(optional)* | Caller-provided `## QA Rubric` file or section | Overrides the built-in Default General QA Rubric whenever the current project defines format-specific rules (brand DA, typography floors, no-code policy, unit conventions, retention hooks, or A/B hypotheses). |

- **Optional focus context:** scene source file path, target platform/audience, audio policy (`silent` vs voiced/scored), A/B hypothesis, and transition timestamps worth `--burst` or `--native-burst`.

### 2. Run deterministic telemetry (`scripts/inspect_video.py`)

Because the reviewer subagent runs strictly read-only (no write or shell execution tools), run the bundled stdlib Python 3 + `ffprobe`/`ffmpeg` telemetry script in the parent **before** launching the reviewer:

```bash
python3 "<skill-dir>/scripts/inspect_video.py" "<path/to/video.mp4>" \
  [--out-dir "<dir>"] \
  [--burst START_S END_S] \
  [--native-burst START_S [COUNT=12]]
```

| Flag | Output & Purpose |
| --- | --- |
| `--out-dir <dir>` | Destination for `report.json` and PNGs (defaults to a temp dir `video-reviewer-<slug>-*`). |
| `--burst START_S END_S` | `4×2` (8-frame) micro-transition sheet (`burst_*.png`) with absolute timestamps for fast cuts, wipes, drawer slides, or eases (`< 1.5s`). |
| `--native-burst START_S [COUNT=12]` | `COUNT` (`4–24`) consecutive 1:1 native source frames (`native_burst_*.png`, no fps resampling) to expose frame duplication or cursor/UI jumps. |

For **Pairwise A/B Review**, run `inspect_video.py` on both videos into separate output directories (`<out_dir_a>`, `<out_dir_b>`).

Key generated artifacts:
- `report.json` — container metadata, temporal checks (`black_segments`, `frozen_segments`, `scene_cuts_top`), true effective motion cadence (`>= 0.78 * nominal_fps` gate), audio loudness/true-peak/RMS/silence, warnings, and artifact paths.
- `overview_sheet.png` (`3×3` timestamped contact sheet) and full-resolution `keyframe_*.png` (`open`, `hook_1s`, `mid`, `cut1`/`cut2`, `end`).
- `cadence_burst_*.png` — auto-extracted when effective motion FPS drops below `0.78 * nominal_fps`.
- `safe_zone_sheet.png` + `phone_preview.png` *(auto-generated on vertical `9:16` videos)* — universal `19.5:9` / `20:9` safe-zone overlay + flagship iPhone/Android HUD mockups.

### 3. Read the selected reference files

Read `references/core.md`, the applicable sections of `../reduce-cognitive-load/references/rubric.md` (`Universal` + `Video & Motion`, plus `Diagram & Graph` when frames show diagrams or flows), the applicable sections of `../show-dont-tell/references/rubric.md` (`Universal` + `Video, Motion & Simulation`, plus `Diagram & Spatial Canvas` when frames show diagrams or flows), `references/vertical-9x16.md` when reviewing `9:16` vertical video, and any project/format `## QA Rubric` file so you can inject their full contents directly into the reviewer subagent's system prompt (avoiding sandbox path issues and keeping the critic self-contained).

### 4. Create and launch the read-only reviewer subagent

- **Anti-Anchoring Rule:** Pass the video path(s) and telemetry `<out_dir>` path(s) to the reviewer, **not** a pasted summary of `report.json` metrics or warnings. Let the critic complete Gate 1 (`read_file` on the video at `1.0x`) before reading telemetry.

- **Harnesses with `define_subagent` + `invoke_subagent` (Antigravity):**
  1. Call `define_subagent`:
     - `Name`: `video-reviewer-<slug>` scoped to the profile mix (e.g., `video-reviewer-core`, `video-reviewer-9x16`, `video-reviewer-custom`) so switching format profiles later in the same session never collides.
     - `Description`: `"Adversarial, strictly read-only video critic."`
     - `SystemPrompt`: full contents of `references/core.md`, concatenated with the applicable `../reduce-cognitive-load/references/rubric.md` sections, the applicable `../show-dont-tell/references/rubric.md` sections, `references/vertical-9x16.md` (if vertical `9:16`), and any active project/format `## QA Rubric` section.
     - `EnableWriteTools`: `false`
     - `EnableMCPTools`: `false`
     - `EnableSubagentTools`: `false`
  2. Call `invoke_subagent`:
     - `TypeName`: the exact `Name` defined above
     - `Role`: `"Video Critic"`
     - `Model`: `"inherit"` *(unless the user explicitly requested another model)*
     - `Prompt`: review mode (`Standard Audit` or `Pairwise A/B`), absolute video path(s), telemetry `<out_dir>` path(s) (listing generated PNG filenames if helpful, without spoiling metrics), scene source path (if any), target platform/audience & audio policy (`silent` vs scored/voiced), and any A/B hypothesis or claims to adversarially verify.
  3. Stop calling tools and wait for the subagent's report. For revised takes in the same conversation, run `inspect_video.py` on the new render and message the existing reviewer via `send_message` using its `conversationId` so it verifies whether prior defects were actually resolved.

- **Harnesses without `define_subagent` (Claude Code, Codex, generic subagent runners):**
  - Launch an isolated read-only subagent (no file write/edit or shell permissions) with the assembled `references/core.md` + applicable `../reduce-cognitive-load/references/rubric.md` and `../show-dont-tell/references/rubric.md` sections + optional addenda/rubric prepended to its prompt, followed by the review mode, video path(s), telemetry `<out_dir>` path(s), and context.

### 5. Deliver the verdict and act

Report concisely:
- **Verdict:** `SHIP` | `FIX_BEFORE_POSTING` | `RETHINK` *(plus `Winner: A | B | Tie` in Pairwise A/B mode)*
- **Technical Gate & Rubric Summary:** resolution/aspect, nominal vs. effective motion FPS, audio telemetry (or `silent`), Core Thesis, and pacing call (`too fast / just right / dragging`).
- **Priority-ordered timestamped findings table** (`Severity | Timestamp | Issue | Concrete Fix`) + **Off-Rubric Critiques & Upgrades**.
- Fix `Blocker` and `Major` findings and run a verification pass via the same reviewer subagent before shipping or handing off to project publishing/archiving workflows.
