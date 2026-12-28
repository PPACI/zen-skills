# Adversarial Failure-Mode & Parallel Testing Reference

Checklist for `challenge-my-code`. Load this during Wave 1 (`qa-chaos`, `qa-operator`, `test-architect`) and Wave 3 (`verifier`).

## 1. Failure-Mode Hunt Checklist (`qa-chaos`)

Audit the codebase and test plan against every applicable category:

### Network, WebSockets & Real-Time Streaming
- **Half-open silent drops**: server sends protocol `Ping` without enforcing a `Pong` deadline (zombie tasks leak forever); client socket never runs an app-level `"ping"`/`"pong"` watchdog (offline banner & HTTP fallback never trigger on frozen Wi-Fi).
- **Reconnect storms & duplicate owners**: two tabs or rapid reconnects open duplicate ingest/writer streams, double-counting events or double-billing external APIs (enforce single-owner generation/supersede token).
- **Backpressure & blocking loops**: heavy decode/inference running synchronously inside the socket read loop stalls heartbeats and builds unbounded TCP lag (offload via 1-slot latest-frame-wins channel + blocking worker pool).
- **Abrupt EOF mid-state**: client drops TCP mid-transaction/mid-rally without a close frame (verify clean task teardown, zero corrupted partial records).
- **Clock skew & horizon dead zones**: countdowns or live playheads subtracting server timestamps from raw client `Date.now()` without skew anchoring; staircase live-head timers (`250 ms` React state intervals) letting `<video>` play slightly ahead of the causal horizon past a coverage pad (`e.g. +0.35 s > 0.30 s`) and wiping overlays on/off at 4–5 Hz.
- **Cold-start continuous-playback strobe**: single-frame async polling fighting a 60 fps `requestAnimationFrame` smoother (flashing ON for 16 ms then wiped to `[]`), aggressive `timeupdate` scrub-purges firing during brief normal forward playback gaps, single transient empty WS frames resetting trackers, or oversized chunk precompute locks (`30 s`) starving live overlay updates for 6–10 s at cold start.
- **Static-screenshot blind spot**: tests that only `pause()` media on pre-warmed DBs or assert once after `waitForTimeout(5000)` miss flickering, freezes, and 5 Hz strobes. Any real-time, streaming, or animated UI MUST run continuous temporal DOM/rAF sampling (`100–150 ms` across `5+ s` of real `play()` on cold cache, asserting `0` strobe drops `>0 -> 0` and sustained presence) plus optional short `recordVideo` / multi-frame visual inspection.

### Concurrency, State & Persistence
- **Lock stalls across heavy compute**: fast user-action mutations (`Save`, `Swap`, `End`) awaiting a mutex held for seconds by background compute/precompute (use `try_lock` + async sync or decoupled state).
- **DB / WAL contention**: concurrent reads + writes hitting `SQLITE_BUSY` or blocking async executor threads.
- **Cold-cache file races**: two simultaneous HTTP/Range requests generating the same uncached artifact write to the same `.tmp` path and corrupt output (require unique `.{uuid}.tmp` + atomic rename + RAII cleanup).
- **Stale cross-entity async writes**: switching active entity/match while a slow async API call is in flight applies Entity A's result to Entity B (pin entity ID + generation before awaiting).
- **Frontend lifecycle traps**: raw object references in React `useEffect` deps causing 1 Hz RAF/listener teardown storms on every WS tick; stale closures clobbering user selections on reload; missing `AbortController` cleanup on unmount leaving background batch calls hammering the server.

### Security, Isolation & Degenerate Inputs
- **Routing & isolation bypasses**: trailing slash (`/restricted/` vs `/restricted`) falling through to default SPA handler without setting session/isolation cookies; endpoints missing role/referer/cookie guards; strict lock modes left unchecked.
- **Malformed & degenerate payloads**: empty/truncated/corrupt binary frames or 0-byte uploads overwriting active state or triggering fallback pipelines/paid API calls; path-traversal IDs (`%2e%2e%2f`); degenerate geometry/math propagating `NaN`/`Infinity` into JSON or SVG attributes.
- **Missing external keys/dependencies**: absent API keys causing silent black-hole drops instead of explicit non-fatal status events.
- **Domain/state spoilers & leaks**: causal/live replay modes leaking future records; dual comparators falling back to unrelated items when a slot is empty; modals silently wiping secondary tabs on reopen.

## 2. Parallel Test-Isolation Rules (`test-architect` & Wave 2B)

- **Never mutate process-global state in parallel unit tests**: avoid `set_var` / global singletons for per-test timeouts or configs; pass explicit per-test router/handler overrides or isolated config structs so parallel test threads never race each other.
- **Per-worker isolated data directories**: support a runtime `DATA_DIR` override (while falling back to read-only shared models/static assets) so parallel E2E workers never fight over the same SQLite DB or mutate repo data.
- **Separate legacy-snapshot vs fresh-fixture E2E projects**:
  - Snapshot project clones the seeded DB per worker (safe backup copy + read-only asset symlinks).
  - Fresh-fixture project boots an empty DB + compact committed fixtures + per-worker local mock external API server.
- **Dynamic ephemeral ports & hard teardown**: bind `listen(0)` (never hardcoded port offsets that collide on retries), reset state in `beforeEach` with fresh browser contexts (no cookie leakage), and register `SIGKILL` cleanup on worker teardown AND `process.on('exit')`.
- **Realistic contention ceilings**: when multiple workers or parallel integration tests share a single GPU/NPU/ANE, cap default E2E workers conservatively (e.g. `2`, env-configurable up to `4`) and keep latency assertions honest against real hardware load.

## 3. Verifier Exit Bar (`verifier`, strictly read-only)

1. Full sequential gate passes with `0` failures and `0` retries/flakes (unit/chaos + real-fixture/long + build + multi-worker E2E).
2. `0` orphan server processes remain after E2E exits.
3. Every primary screen screenshot inspected via `read_file`: `0 P0/P1` visual defects, zero horizontal overflow across target desktop & tablet viewports, zero forbidden internal jargon or `NaN` strings.
4. Clean Git hygiene: zero accidental DB edits, zero binaries `> 2 MB`, zero `.tmp` leftovers.
