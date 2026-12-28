---
name: challenge-my-code
description: Use when invoked via /challenge-my-code, before a high-stakes launch, live event, or demo, or inside long multi-feature loops (ship-a-product, tokenmaxx) to stress-test code with independent adversarial QA agents, anticipate concrete failure modes, fix discovered bugs, and lock them down with fast parallel unit, real-fixture, and multi-worker E2E test suites.
---

# Challenge my code (`/challenge-my-code`)

Stress-test an integrated codebase like a hostile production environment before users or live events do. Instead of dogmatic mock-heavy TDD, combine independent read-only adversarial QA experts, real-fixture/real-pipeline tests, parallel test workers, peer-to-peer bug routing, and a strictly read-only full-gate verifier.

## When to skip

Skip for tiny single-file edits, pure documentation changes, or early prototypes whose architecture is not yet wired.

## Core principles

1. **Risk-driven adversarial testing over dogmatic TDD**: do not pad trivial getter tests or mock away the real engine. Hunt real failure modes first, exercise real decoders/models/DBs/browsers on committed fixtures, and lock every discovered bug with a targeted non-regression test.
2. **Independent eyes find what authors normalize**: the agent that wrote a feature rarely tries to break it with half-open sockets, rapid route unmounts, trailing-slash bypasses, or 60-second lock stalls. Audit with read-only specialists who cannot edit code.
3. **Zero fake isolation, zero test flakes**: parallel test workers must never collide on shared DBs, static ports, or process-global environment variables, and must never leave orphan server processes behind.
4. **Peer-to-peer bug bounce**: keep fixers parked (`waiting`, zero token cost) while parallel test tracks run; any real production bug discovered by a test track routes directly to the owning fixer with exact repro + root cause.

## Workflow

Read [references/failure-modes.md](references/failure-modes.md) for the adversarial failure-mode checklist, parallel test-isolation rules, and verifier exit criteria.

This skill explicitly authorizes calling the `swarm` tool to run parallel audit, fix, test, and verification waves (load `swarm_pane` if available; add `monitor` if `swarm_monitor` is in your skill list; on harnesses without `swarm`, run equivalent read-only and disjoint-ownership subagents). Leave `model` unset unless the user requests a specific model.

### 1. Wave 1 — Independent Failure-Mode Audit & Test Plan (read-only, parallel)

Name the swarm (`swarm{action:"title"}`) and launch **3 strictly read-only specialists in parallel**:

1. **`test-architect`**: audits the target surfaces (HTTP/WS routes, background workers, state machines, UI flows, existing test config, committed fixtures) and drafts a **3-track parallel test plan** with strictly disjoint file ownership and worker-isolation hooks (`DATA_DIR` override, ephemeral ports). Posts the draft to `@qa-chaos @qa-operator`.
2. **`qa-chaos` (Systems, Concurrency, Network & Security Critic)**: independently audits the codebase and reviews the plan against [references/failure-modes.md](references/failure-modes.md) (disconnects & half-open sockets, backpressure, malformed inputs, DB/lock contention, cold-cache file races, stale cross-entity/closure races, security/isolation bypasses, unmount/abort leaks, clock skew, `NaN` propagation, parallel worker traps).
3. **`qa-operator` (Real-World Operator & Demo Critic)**: independently audits realistic high-pressure user journeys, state-machine edge cases, multi-screen sync, empty-to-populated honesty, domain/compliance rules (reuse any project domain reviewer or skill), and multi-viewport layout/touch resilience.

Both QA critics post prioritized **real audited bugs (`P0`/`P1`)** + **concrete adversarial test scenarios** to `@coordinator`. Kill Wave 1 read-only agents once their findings are on the board.

### 2. Wave 2A — Fix Audited P0/P1 Bugs & Isolation Prep (parallel, disjoint)

Before running parallel test tracks, fix every concrete P0/P1 bug surfaced in Wave 1 and land runtime isolation primitives (`DATA_DIR` env override, ephemeral port support, per-test timeout hooks):

- Spawn strictly disjoint fixers (typically `backend-fixer` and `frontend-fixer`).
- **Workspace rule**: use `workspace:"inherit"` with **strictly disjoint file ownership** when the repo relies on heavy gitignored caches, `node_modules/`, local ML weights, or DB snapshots that would be missing or slow to rebuild in fresh worktrees; use `workspace:"share"` only when worktrees are lightweight.
- Optionally start scaffolding the E2E harness (`e2e-playwright`) in parallel if its files (`playwright.config.*`, `e2e/*`) are 100% disjoint from backend/frontend code, holding execution until both fixers rebuild.
- When fixers finish, **leave them parked in `waiting` state** (do not kill yet) so Wave 2B/3 can bounce newly discovered production bugs straight back to them with warm context.

### 3. Wave 2B — Parallel 3-Track Hardening Suites (peer-to-peer bug routing)

Launch up to 3 disjoint test tracks in parallel (adapt tracks to the stack):

1. **Track A — Fast Parallel Unit & Integration Chaos Suite**: isolated temp dir/DB + ephemeral `127.0.0.1:0` server per test, zero process-global env-var mutations across parallel threads. Covers full state-machine matrices, security/permission bypasses, malformed/corrupt payloads, concurrent DB/WAL stress, cold-cache file concurrency, backpressure, and half-open timeouts.
2. **Track B — Real-Fixture / Real-Pipeline Suite** *(when media, ML, streaming, or heavy engines exist)*: streams or feeds real committed compact fixtures through real decoders, models, and storage under realistic load and mid-stream disconnects — catching physics, noise, timing, and threshold bugs that synthetic mocks hide.
3. **Track C — Multi-Worker Parallel Browser E2E Suite** (`test-the-ux` / Playwright, `workers >= 2`): per-worker isolated `DATA_DIR` / cloned DB snapshot, dynamic ephemeral ports (`listen(0)`), per-test state reset, `SIGKILL` cleanup on teardown + process exit (`0` orphan processes), fail-fast `pageerror` / `console.error` / HTTP `>= 400` listeners. Exercises real workflows, **continuous cold-start `play()` temporal sampling (`100–150 ms` over `5+ s`, `0` strobe/flicker drops)** on any real-time/video/animated view, offline/reconnect storms, rapid route-switch/unmount aborts, multi-viewport layout/jargon/NaN gates, and captures clean full-window screenshots (`Screenshot: <path> | <caption <= 10 words>`).

**Direct bounce protocol**: if any test track hits a real production bug outside its file ownership, it posts the exact failing test, repro, and root cause directly to `@backend-fixer` or `@frontend-fixer`, waits for the fix + rebuild, and re-runs until green.

### 4. Wave 3 — Independent Full-Gate Verifier & Visual Audit (strictly read-only)

Kill completed test-author workers once green (keep fixers parked on standby) and spawn a strictly **read-only `verifier`**:

1. Runs the **entire verification gate sequentially** with zero other workers touching the build, GPU, or CPU (unit/chaos + real-fixture/long + build + multi-worker E2E).
2. Confirms **`0` orphan server processes** after E2E exit and clean Git hygiene (no unintended DB churn, no binaries/temp files).
3. Inspects every primary screenshot via `read_file` for visual defects, clipping, overlap, raw keys, or domain jargon leaks.
4. Bounces any late flake, race condition, or visual defect directly to the owning fixer/author and re-runs cleanly until **`VERIFIED GREEN` (`0` failures, `0` flakes, `0 P0/P1`)**.

### 5. Close cleanly

- Update `CHANGELOG.md` (`## [Unreleased]`) with fixed bugs, new suites, and measured verification counts; commit/push **only when authorized** by the user or project `AGENTS.md`.
- Kill finished non-monitor workers and post one line `[done] <summary>` (no `@` mention) to quiet the monitor.
- Report a concise executive summary: full-gate counts & durations, real bugs caught & fixed, and exact commands to re-run the parallel suites.
