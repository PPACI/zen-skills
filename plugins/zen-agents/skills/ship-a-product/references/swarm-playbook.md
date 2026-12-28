# Autonomous Product Swarm Playbook

Reference checklist for `ship-a-product`. Load this before launching the swarm and before signing off on Phase B QA.

## 1. File-Ownership Partitioning & Workspace Choice (Prevent Collisions)

- Assign **explicit exclusive ownership** of files/directories in every worker brief and list forbidden paths explicitly.
- **Choosing `workspace:"share"` vs `workspace:"inherit"`**:
  - Use `workspace:"share"` when worktrees are lightweight and authors compile/edit concurrently.
  - Use `workspace:"inherit"` with **strictly disjoint file ownership** when the repo depends on heavy gitignored caches, dependencies, or local assets (`target/`, `node_modules/`, `data/models/`, local DB snapshots) that would otherwise be rebuilt or missing in fresh worktrees.
- Designate **one** worker (typically `backend-core`) as the sole owner of shared manifests and registration files (`Cargo.toml` / `package.json`, `main.*`, root router) and forbid other workers from touching them directly.
- Forbid parallel authors from running `git commit` until the final release pass when sharing a single working copy (prevents `.git/index.lock` races).
- Never commit raw media, datasets, model weights, or runtime DB churn; store bulk assets outside Git and verify `.gitignore` before staging.

## 2. Three-Phase Independent QA Protocol

### Phase A — Early Contract Audit (while authors build)
`qa-reviewer` audits every schema/API contract posted on the board for:
- Exact field-name parity between backend responses and frontend consumers (prevents `NaN`, `undefined`, and crash-on-wrapper bugs).
- Domain statistical/safety invariants (sample-size locks, confidence intervals, significance tests, directional wording, role/permission isolation).
- Universal **Click-to-Evidence** IDs on every aggregated bucket or chart point.
- Persistence survival across restarts for every user action button (`Save`, `Lock`, `Override`, `Export`).

### Phase B — Adversarial Hardening & Parallel Test Swarm (after integration)
Before calling a multi-feature build ready, run a dedicated risk-driven hardening swarm (prefer risk-driven adversarial tests on real pipelines over dogmatic mock-heavy TDD):

1. **Read-Only Audit & Plan Wave**:
   - `test-architect` maps every live/async/UI surface and designs a disjoint 3-track test plan.
   - `qa-chaos` audits real failure modes in code and challenges the plan across this mandatory checklist:
     - *Network & real-time*: Wi-Fi drops, half-open sockets (missing Pong/app-level heartbeat deadlines), reconnect storms, duplicate/out-of-order frames, single-owner ingest vs dual-tab double-billing, backpressure/OOM when inference lags behind ingest.
     - *Concurrency & persistence*: DB/WAL lock contention under parallel writes, blocking mutexes held across long compute stalling fast UI mutations, cold-cache concurrent file generation (require unique `.{uuid}.tmp` + atomic rename), stale cross-entity/match-switch async writes, React stale closures & effect dependency teardown storms.
     - *Security & malformed inputs*: trailing-slash/path-traversal bypasses, stripped/cross-origin Referer, strict session locks, empty/truncated/corrupt uploads & binary frames, missing API keys (explicit non-fatal warning, never silent drop), `NaN`/non-finite propagation, unmount `AbortController` leaks, client/server clock skew.
     - *Parallel test hygiene*: zero process-global `set_var`/singleton mutations across parallel test threads, isolated per-worker `DATA_DIR` + cloned DB snapshot, dynamic ephemeral ports (`listen(0)`), and `SIGKILL` cleanup with `0` orphan processes.
   - `qa-operator` audits high-pressure real-world workflows, state-machine edge cases, multi-screen sync, empty-to-populated honesty, and multi-viewport layout/touch targets.
2. **Parallel Fix + 3-Track Test Execution (peer-to-peer bounce)**:
   - Fix audited P0/P1 bugs + isolation hooks first (`backend-fixer`, `frontend-fixer`), then keep fixers parked (`waiting`) on standby.
   - Run 3 disjoint test tracks in parallel: (a) fast parallel unit/integration chaos tests, (b) real-fixture/real-pipeline streaming & concurrency tests (exercising real decoders/models/DBs, not synthetic stubs), and (c) multi-worker Playwright E2E (`workers >= 2`, isolated server/DB per worker).
   - Route any bug discovered by a test track directly to `@backend-fixer` / `@frontend-fixer` with exact repro + root cause, then re-verify immediately.

### Phase C — Live 3-Persona Playwright Simulation & Independent Full-Gate Verifier
Run `test-the-ux` against the real compiled app using **Playwright (`channel: 'chrome'`)** with fail-fast `pageerror`, `console.error`, and HTTP `>= 400` listeners (using Chrome DevTools MCP when diagnosing tricky DOM/layout/network trace failures, never background-tab or stealth `chrome-cdp` captures):

| Persona | What it simulates | Hard failure triggers (`P0`/`P1`) |
| --- | --- | --- |
| **1. Operational User** | Core workflow under real time/attention pressure, live media/overlay sync, safety/compliance boundaries, primary glanceable view. | Slow/cluttered glance view, stale overlays after scrubbing (`> 0 ms`), blank/undecoded media (`readyState < 2`), entity label flips or detached trails, compliance/isolation leak (forbidden DOM tag or missing server `403`), broken live controls. |
| **2. Power User / Operator** | Multi-item library, full CRUD persisting across `page.reload()`, deep editing/validation shortcuts, imports/exports, filters, diff/audit drawers, undo/reversibility. | Blank-screen crash on mutation, `NaN`/broken metric, dead filter or fake placeholder, timeline/banner ID mismatch, text clipping/overlap, WCAG `aria-label` mismatch, raw internal keys or mixed languages. |
| **3. Buyer / Decision-Maker** | First-impression pitch test vs. category incumbents, SaaS onboarding (with deep-link safety & Settings replay), visual craft, data honesty. | Feels like a generic AI wrapper, onboarding hijacking direct links, dead whitespace `> 40%`, defensive/reassuring microcopy, ungrounded AI claims without clickable proof, unverified synthetic demos disguised as measured data. |

Required Phase C output from the strictly **read-only `verifier`**:
1. Clean sequential execution of the **entire repo gate** (unit/chaos + real-fixture/long + build + multi-worker `npm run test:e2e`, `trace: 'retain-on-failure'`) with zero external build/GPU/ANE contention and `0` orphan processes afterwards.
2. Full-window decoded screenshots of every primary screen, each inspected via `read_file`.
3. Verdict: `PASS` or `NEEDS FIXES`.
4. Priority table: `Severity (P0/P1/P2) | Owner | Location | Failure | Concrete Fix`.
5. **Pitch & WOW Score (`X/10`) + Top 3 High-Impact Polish Upgrades** (concrete changes that turn a functional app into a flagship product).

Do not ship until a re-verification round returns **`PASS` with `0 P0`, `0 P1`, `0` flakes, and `100%` full-gate green**.

## 3. Honest ML / Data Sub-Track Rules (When Applicable)

When a product track includes training, fine-tuning, or data evaluation:
- Download or curate diverse multi-source test samples outside Git and freeze a **strictly unseen sealed holdout split** before training/tuning.
- Benchmark the custom model side-by-side against the baseline on the sealed holdout (latency/throughput + primary precision/recall + false-positive modes).
- Report wins **and** honest limitations in `benchmarks/.../RESULTS.md`; prefer a hybrid deployment (each model doing what it objectively won) over hiding weak classes.

## 4. Final Release Checklist

- [ ] All unit/chaos tests, real-fixture pipeline tests, production builds, and the multi-worker Playwright E2E suite (`npm run test:e2e`) pass cleanly via an independent read-only `verifier` (`0` failures, `0` flakes, `0` orphan processes, `0` console/HTTP `>= 400` errors).
- [ ] Phase B adversarial failure-mode hardening and Phase C live browser QA passed (`0 P0`, `0 P1`) and coordinator visually inspected key final decoded screenshots.
- [ ] Zero binary media, weights, Playwright artifacts (`test-results/`, `playwright-report/`), secrets, or stray scratch files staged in Git.
- [ ] `CHANGELOG.md` and roadmap/issue tracker updated with commit hash, test counts, QA verdict, and honest v1 limits (commit/push only if authorized).
- [ ] Board closed cleanly (`[done] ...` without `@` to quiet monitor; idle finished workers cleaned up).
