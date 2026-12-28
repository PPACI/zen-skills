---
name: test-the-ux
description: Use when invoked via /test-the-ux, when verifying a live web app in a real browser before shipping, when reproducing visual/sync/state bugs that unit tests and static UI reviews miss, or when setting up a permanent Playwright E2E invariant gate for an interactive frontend.
---

# Test the UX (`/test-the-ux`)

Audit a live, running web application like an adversarial end user using an isolated real browser (Playwright with `channel: 'chrome'`), fail-fast console/network listeners, domain runtime invariants, and direct visual inspection of decoded screenshots.

> **Why this exists alongside `review-ui`:** Static code review and passive screenshot audits (`review-ui`) catch layout, affordance, and copy defects, but cannot see stale overlays during scrubbing, background-tab black video frames, silent `200 OK` response-shape crashes, mid-motion entity label flips, broken CRUD persistence across reloads, or `aria-label` mismatches. `test-the-ux` catches runtime failures *before* a human opens the browser.

## When to skip

Skip for static mockups, non-web CLIs, or pure library refactors with no rendered UI (use `review-ui` for static mockup/code audits).

## Browser Engine & Isolation Rules

- **Prefer Playwright with `channel: 'chrome'`** for product QA: uses real system Chrome codecs (native H.264/MP4, WebGL, AudioContext) in an isolated incognito context with zero interference with the user's open tabs, full `pageerror` / `console.error` / network interception, and failure traces (`trace: 'retain-on-failure'`).
- **Never trust background-tab or stealth CDP captures for media/animation QA:** throttled background tabs defer `<video>` decode (`readyState: 0`) and `requestAnimationFrame`, producing false-positive checks over blank frames.
- **Pair with Chrome DevTools MCP** *(when available)* for interactive DOM, layout, console, and network inspection when diagnosing a failing Playwright trace.
- **Run against an isolated test port** (e.g. `PORT=3099` via Playwright `webServer`) so tests never collide with a developer's active local server.

## Workflow

### 1. Map the app's runtime invariants

Read [references/invariant-catalog.md](references/invariant-catalog.md) and select every applicable invariant class for the target app:

1. **Zero Silent Failures & Network Hygiene** *(always)*
2. **Real Media Decode & Temporal Sync** *(any video, audio, timeline, animation, or frame-stepper)*
3. **Cross-Widget State Parity & Mutation Stability** *(any master-detail, timeline, list, or multi-panel workspace)*
4. **Entity Continuity & Domain-Physics Invariants** *(any spatial canvas, map, tracker, or streaming visualization)*
5. **Full Interactive Lifecycle, CRUD & Reload Persistence** *(any editable library, filters, drawers, async queues, or onboarding)*
6. **Accessible Selector Parity & Visual Hygiene** *(always)*
7. **Permission Isolation & Multi-Input Honesty** *(any restricted/public route, role boundary, or multi-file/multi-mode app)*

### 2. Wire or update a permanent Playwright E2E gate

If the web frontend lacks Playwright, install `@playwright/test` (`npm i -D @playwright/test`), add `"test:e2e": "playwright test"`, create `playwright.config.ts` (`channel: 'chrome'`, target viewport e.g. `1440×900`, `webServer` on an isolated port, `trace: 'retain-on-failure'`), and gitignore `test-results/` and `playwright-report/`.

Write clean, deterministic specs in `e2e/` using the **Fail-Fast Runtime Spy** pattern from `references/invariant-catalog.md`:
- Attach `page.on('pageerror')`, `page.on('console')` (`error`), and `page.on('response')` (`status >= 400`, excluding explicitly asserted `403`/`404` probes) to every test.
- **Anti-Vacuity Rule:** every loop or media assertion must assert a minimum non-zero sample count (`framesEvaluated >= 10`, `videoWidth > 0`, `readyState >= 2`, actual DOM/value delta) so empty states never produce a false green test.
- **Continuous Temporal Probe Rule:** never test video, streaming, or animated overlays exclusively with `pause()` or a single check after `waitForTimeout(...)` on pre-warmed caches. Run real `play()` on a cold/uncached state while sampling DOM/SVG presence every `100–150 ms` (or via `rAF`) for `5+ s`, asserting `0` strobe drops (`>0 -> 0`), bounded cold-start time-to-first-overlay, and sustained coverage alongside `0 ms` scrub purge.
- **Idempotence Rule:** never pollute shared local DB/caches in ways that make run #2 fail; stub slow/precompute endpoints or clean up created CRUD test records before ending the test.

### 3. Run the suite and inspect real decoded screenshots (and motion clips)

Run `npm run build && npm run test:e2e`. Capture full-window screenshots on primary states (especially decoded video + overlaid graphics, active drawers, and restricted views) and **inspect every captured screenshot directly with `read_file`**. For real-time/video/animated surfaces where a single PNG cannot reveal blinking, stutter, or freezes, pair temporal DOM telemetry with a short Playwright `recordVideo` clip (or multi-frame strip spaced `200 ms` apart) inspected via `read_file` / `review-video`.

Verify visually what DOM assertions can miss:
- Overlay graphics align pixel-accurately with underlying decoded media (no frozen/offset skeleton, no floating disconnected trails, no opaque sprite boxes).
- Active controls, badges, and tooltips stay inside viewport bounds with zero clipping or dead whitespace `> 40%`.
- No blank/black media frames where decoded content is expected.

### 4. Fix root causes and re-verify until green

When a test or visual check fails:
1. Diagnose the real root cause (never weaken an invariant or loosen a spy to silence a real bug).
2. Fix the application bug (and add a targeted regression assertion if the bug was spotted visually).
3. Rebuild and re-run the full suite until **`100%` of specs pass**, **`0` console/page/HTTP errors**, and **visual inspection is clean**.

### 5. Report measured evidence

Deliver a concise verification table:
- `Spec / Invariant | Result | Runtime | Evidence (counts, delta, or screenshot)`
- List every bug caught and fixed during the pass, plus any remaining `P2` polish items.
