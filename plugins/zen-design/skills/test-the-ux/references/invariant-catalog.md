# Runtime UX Invariant Catalog

Generic runtime bug classes observed in real interactive web applications that escape unit tests, static code review, and screenshot-only audits. Apply every class relevant to the app under test.

## 1. Zero Silent Failures & Network Hygiene *(Mandatory)*

Attach a fail-fast spy to every Playwright test:

```ts
function attachRuntimeSpy(page: Page, allowHttp?: (url: string, status: number) => boolean) {
  const errors: string[] = [];
  page.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
  page.on('console', (m) => {
    if (m.type() === 'error') errors.push(`console.error: ${m.text()}`);
  });
  page.on('response', (r) => {
    if (r.status() >= 400 && !allowHttp?.(r.url(), r.status())) {
      errors.push(`HTTP ${r.status()} ${r.url()}`);
    }
  });
  return {
    assertClean() {
      expect(errors, `Runtime errors detected:\n${errors.join('\n')}`).toEqual([]);
    },
  };
}
```

Catches:
- Missing assets (`/favicon.ico` 404, broken icons/images, missing chunks).
- Silent `200 OK` API contract mismatches that crash the UI on state mutation (e.g., an endpoint returning `{ item }` when the client expects the bare object, causing a white-screen crash).
- Unhandled promise rejections during rapid route switches or aborted fetches.

## 2. Real Media Decode & Temporal Sync *(Video, Audio, Timelines, Frame Steppers)*

Never assert only that a `<video>` element exists. Verify live media behavior:
- **True decode:** wait for `video.readyState >= 2 && video.videoWidth > 0` before taking evidence screenshots or reading geometry.
- **Initial segment seek:** opening a specific clip or event must seek the player to the segment's real start timestamp — never sit at `0:00` on an unrelated black intro frame.
- **0 ms synchronous scrub purge vs. forward playback continuity:** when scrubbing far from the current timestamp (`seeking`, backward jump, or large forward jump while new data is still in flight), stale overlays MUST clear synchronously (`0 ms`). Conversely, during **continuous normal forward `play()`** (including cold/uncached start), brief async gaps MUST NOT strobe overlays ON/OFF at 4–5 Hz: sample overlay elements every `100–150 ms` (or via `rAF`) across `5+ s` of live playback and assert **`0` strobe drops (`>0 -> 0`)**, sustained presence, and zero dead-zone wipes between playhead time and causal/live horizons.
- **Motion evidence beyond static PNGs:** a single screenshot cannot detect flicker, stutter, or 4-second cold-start freezes. Pair continuous DOM/SVG temporal sampling with a short Playwright `recordVideo` clip (or frame strip every `200 ms`) whenever auditing live video or animated overlays.
- **Stale async reply discard:** if an async request for timestamp `t1` resolves after the playhead moved to `t2`, discard it rather than overwriting `t2`'s UI.
- **Frame-accurate stepping:** clicking `+1 frame` / `-1 frame` (or keyboard step shortcuts) MUST advance **both** the overlay/annotation index **and** `video.currentTime` (and visually change the decoded frame).
- **Zero dishonest fallback:** if annotations or derived data do not exist for the selected clip/item, show an honest empty/extract prompt — NEVER silently bind another clip's overlay data onto the current video.

## 3. Cross-Widget State Parity & Mutation Stability

Whenever the same entity or active selection appears in multiple panels (e.g. timeline pill + status banner + sidebar + inspector):
- **Identifier & count parity:** active `#N`, label, timestamp, and total count must match 100% across every widget; never let one widget display `#38` while another shows `#41` due to duplicate/overlapping records or hidden clipping.
- **Zero duplicate overlapping segments:** verify sequential timelines/schedules contain zero overlapping duplicate intervals from mixed detector/pipeline versions, and never clip the currently active item out of view.
- **Mutation stability:** analyzing, editing, or enriching item `#N` must update `#N` in place — never shift, renumber, or reorder sibling items underneath the user.
- **Spatial viewport stability:** clicking an item already visible inside a scrollable timeline, list, or canvas must move only the playhead/selection indicator, never jump or re-center the viewport underneath the cursor.

## 4. Entity Continuity & Domain-Physics Invariants *(Spatial Canvases, Maps, Trackers)*

When rendering tracked entities, markers, or trails over time, step across `>= 10` consecutive frames/ticks and assert physical invariants (never pass vacuously with `0` evaluated frames):
- **Bounded motion / no teleportation:** across small `dt`, matched physical entities cannot jump beyond realistic speed or cross illegal domain boundaries (e.g. partition lines, walls, zones).
- **Identity & label immutability:** a continuously tracked physical entity must never flip its label/ID mid-motion between consecutive close frames (`dist < threshold => same label`). When checking nearest-neighbor matches, distinguish a newly appearing entity standing beside an already-persisting neighbor (whose original label is still present at the same spot) from a true flip.
- **Cardinality / bijection rules:** enforce uniqueness invariants per group/zone (e.g., zero duplicate labels/IDs in the same group, at most one unique-role token per side).
- **Anchored geometry (zero detached trails):** motion trails, connectors, and callouts must terminate directly at their owning entity's current coordinates and reset cleanly on seeks, rewinds, or large jumps — never leave orphaned floating segments across the canvas.

## 5. Full Interactive Lifecycle, CRUD & Reload Persistence

Exercise real end-to-end mutations, not just read-only page loads:
- **Complete CRUD + reload truth:** on every user-managed collection (teams, items, records, presets), test Create, Edit, and Delete (plus active-reference delete guard if applicable), reload the page (`page.reload()`), and verify mutations persisted cleanly. Delete temporary test records afterward so the suite stays idempotent.
- **Reversibility:** dismissing a detail card, banner, or drawer must leave a visible 1-click path to reopen it without losing state.
- **Real control efficacy (no dead/fake controls):** switching filters, tabs, search queries, or operating modes (e.g. live vs. post-session review) must visibly mutate the rendered list/metrics — catch controls wired to no-op handlers or static mocks.
- **Async progress & ordering:** long multi-step jobs must expose non-blocking progress/ETA feedback and process sequential items in expected chronological order.
- **Onboarding & deep-link safety:**
  - First-visit guided tour opens on the entry route, advances cleanly across targets with visible in-viewport tooltips, persists dismissal across reload, and can be replayed from Settings.
  - Direct-linking any inner route (`/workspace`, `/detail`) or restricted route MUST NOT be hijacked by first-visit onboarding modals.

## 6. Accessible Selector Parity & Visual Hygiene

- **WCAG 2.5.3 Label-in-Name:** never set an `aria-label` that contradicts a button's visible text (e.g. visible `"Edit team"` with `aria-label="Modify selected group"` breaks both screen readers and semantic Playwright locators).
- **Viewport containment:** assert primary tooltips, popovers, drawers, and modals stay completely within `[0, viewportWidth] × [0, viewportHeight]` with non-zero bounding boxes.
- **No silent visual regressions:** inspect captured screenshots directly via `read_file` for text collisions, clipped numbers, unintended horizontal overflow, mixed-language error strings, or dead whitespace `> 40%`.

## 7. Permission Isolation & Multi-Input Honesty

- **Restricted / compliance routes:** on read-only, public, or regulation-bound routes, assert forbidden DOM elements (`<video>`, `<audio>`, edit forms, onboarding overlays) count `=== 0`, AND fire explicit API probes against forbidden backend endpoints to prove server-side `403` enforcement (never rely on UI hiding alone).
- **Multi-input portability:** verify the UI never hardcodes single-sample names, coordinates, exclusion regions, or fallback assets; missing data for a second input must yield an honest empty state or calibration prompt.
