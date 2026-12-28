---
name: ship-a-product
description: Use when invoked via /ship-a-product, or when given creative autonomy to take a product vision, major feature expansion, or epic from market/domain critique through UX mapping, tracked roadmap, parallel swarm implementation, live multi-persona browser simulation, and verified release without AI slop.
---

# Ship a product (`/ship-a-product`)

Turn an open-ended product vision into a verified, pitch-ready release using adversarial domain critique, non-redundant UX mapping, ownership-safe parallel swarming, and live multi-persona browser QA. Pairs cleanly with `/goal` for long autonomous runs.

## When to skip

Skip for single-file fixes, isolated refactors, or tasks whose spec and UI are already locked (use `iterate-to-goal`, `pitch-me-ui`, or normal implementation instead).

## Core anti-slop invariants

1. **Challenge before building**: never jump straight from a prompt to code. Kill shiny gadgets and missing-table-stakes traps upfront via independent read-only critics.
2. **Hard separation of calculation vs. synthesis**: never let an LLM perform arithmetic on raw bulk dumps or emit arbitrary unverified HTML/CSS. Ground numbers in deterministic queries/tests and link every displayed metric to its underlying evidence (*Zero Dead Pixels*).
3. **Honesty over demo theater**: no fake filter buttons, no hardcoded single-demo fallbacks, no fudged benchmarks. Report real measured wins alongside real limits.
4. **Risk-driven adversarial hardening over dogmatic TDD**: long multi-feature builds always hide concurrency, network, state-sync, and real-data bugs that happy-path unit mocks miss. Before shipping, unleash independent read-only QA experts (`qa-chaos` + `qa-operator`) to hunt concrete failure modes, then lock every fix with fast parallel unit/chaos suites, real-fixture pipeline tests, and multi-worker browser E2E.
5. **Live verification or it didn't ship**: unit tests alone miss UI crashes, text collisions, and awkward flows. Every ship requires a real browser walkthrough simulating real users plus an independent read-only full-gate verifier until `0 P0`, `0 P1`, and `0` flakes remain.

## Workflow

Read [references/swarm-playbook.md](references/swarm-playbook.md) for the track split, 3-phase QA protocol (Contract → Adversarial Hardening Swarm → Live Multi-Persona & Independent Verifier), failure-mode matrix, and release checklist.

### 1. Run an adversarial market & domain study

Before proposing a roadmap:

- Audit the current repo (code, data schema, existing tests, real gaps) and research direct market incumbents to separate **Table Stakes** (missing items that make experts dismiss the product in 5 minutes), **Unfair Advantages / Moats**, and **Traps to kill**.
- Spawn **2 strictly read-only critics in parallel** (`define_subagent` with `EnableWriteTools: false` + `invoke_subagent`, `model: inherit`, or isolated read-only subagents):
  1. **Domain / Business Operator Critic** *(reuse the project's domain reviewer agent if present, or cast an industry practitioner + buyer)*: audits real-world workflow fit, time-pressure constraints, compliance rules, and statistical/domain rigor (`SHIP / REVISE / BLOCK`).
  2. **Product & Systems Innovation Strategist**: challenges naive wrappers, defines deterministic vs. reasoning boundaries, identifies category-defining moats, and elevates pitch/WOW polish.

### 2. Map the UX and lock a tracked roadmap

- Apply `map-the-ux` principles: group screens by **actor × operating moment × attention budget** into a minimal Hub + 3–6 specialized surfaces with closed cross-screen loops and explicit *Do-Not-Include* boundaries.
- Convert the vetted scope into a **parent Epic + child user stories** (GitHub Issues/Project board when the repo uses one, otherwise a local milestone plan) with concrete acceptance criteria and explicit cuts.
- If the user asked for interactive alignment, pause once to confirm the roadmap; if the user granted full autonomy (e.g. `/goal` + carte blanche), proceed directly to Step 3.

### 3. Partition and launch an ownership-safe swarm

This skill explicitly authorizes calling the `swarm` tool to run parallel implementation and verification tracks (load `swarm_pane` if available; add `monitor` if `swarm_monitor` is in your skill list; on harnesses without `swarm`, use parallel subagents with equivalent disjoint file ownership).

- **Name the swarm** (`swarm{action:"title"}`) and split work into **3–5 strictly disjoint file-ownership tracks** (no two authors ever edit the same file), typically:
  1. `backend-core`: schema, domain engine, interoperability, core APIs, and final module wiring.
  2. `logic-or-harness` *(when applicable)*: isolated subsystem (e.g., deterministic agent harness, query tools, provenance) exposed via a clean router/API hook.
  3. `ml-or-data` *(when applicable)*: real dataset/benchmark/fine-tuning pipeline evaluated honestly on a sealed holdout (`iterate-to-goal`), with media/weights strictly outside Git.
  4. `frontend-ui`: full multi-screen UI, design-system polish, interactive flows, and pitch/demo mode.
  5. `qa-reviewer`: strictly read-only contract auditor + live browser multi-persona simulator.
- Leave `model` unset on `swarm{action:"add"}` so workers run on the user's chosen model. Keep coordinator turns short: review board posts, unblock peers, never code inline.

### 4. Enforce Contract-First Phase A QA

Instruct every author to post its exact DB/API/JSON schemas to the board within its first few minutes. Have `qa-reviewer` audit all posted contracts immediately for field mismatches, missing statistical/safety guards, compliance leaks, or dead-end links so bugs are fixed *before* integration.

### 5. Run an Adversarial Hardening & Parallel Test Swarm (Phase B QA)

Once feature tracks compile and wire cleanly, run a dedicated **bug-hunting & test-hardening swarm** before sign-off (never skip this on multi-feature or long `/goal` runs):

- **Wave B1 — Independent Failure-Mode Audit & Test Plan (read-only, parallel)**:
  1. `test-architect`: maps every live, async, stateful, and UI surface plus committed real fixtures; designs a 3-track parallel test plan with disjoint file ownership and worker-isolation hooks (`DATA_DIR` override, ephemeral ports).
  2. `qa-chaos` *(Systems, Concurrency, Network & Security Critic)*: hunts real failure modes in the integrated code — disconnects & half-open sockets, reconnect storms, backpressure/OOM, malformed/corrupt payloads, DB/WAL lock contention, cold-cache file races, stale cross-entity/closure races, security/isolation bypasses, unmount/abort leaks, clock skew, `NaN` propagation, and parallel test-worker collisions.
  3. `qa-operator` *(Real-World Workflow & Demo Critic)*: stress-tests high-pressure operator journeys, state transitions, multi-screen sync, empty-to-populated honesty, and multi-viewport layout/touch resilience.
- **Wave B2 — Fix Audited Bugs + Implement 3 Parallel Test Tracks (peer-to-peer bug bounce)**:
  - Land audited P0/P1 fixes first on strictly disjoint fixers (`backend-fixer` / `frontend-fixer`), including test-isolation hooks (`DATA_DIR`, ephemeral ports). Keep fixers parked in `waiting` state while tests run.
  - Fan out 3 disjoint test tracks in parallel:
    1. **Fast Parallel Unit/Integration Chaos Suite**: isolated temp dir/DB + ephemeral port per test (never mutate process-global env vars across parallel threads), covering state machines, security matrices, WAL/concurrency stress, malformed payloads, and half-open timeouts.
    2. **Real-Fixture / Real-Pipeline Suite**: stream or feed real committed fixtures through the actual processing/ML/storage pipeline under backpressure and abrupt disconnects — never rely solely on mocks that mask real timing, noise, or physics bugs.
    3. **Multi-Worker Isolated E2E Suite** (`workers >= 2`, per-worker isolated DB/server, ephemeral ports, `SIGKILL` teardown, `0` orphan processes): runs real workflows, offline/reconnect chaos, rapid route-switch/unmount aborts, and multi-viewport gates in parallel.
  - **Direct peer-to-peer bug routing**: whenever a test track uncovers a real production bug, it posts the exact repro + root cause directly to the owning fixer (`@backend-fixer` / `@frontend-fixer`) and re-runs once fixed.

### 6. Run Live Multi-Persona Simulation & Independent Full-Gate Verifier (Phase C QA)

- Apply **`test-the-ux`** (Playwright `channel: 'chrome'` + fail-fast `pageerror` / `console.error` / HTTP `>= 400` listeners; Chrome DevTools MCP for tricky DOM/network failures; never `chrome-cdp` for product QA) across **3 distinct personas** with **anti-vacuity assertions** (`frames/items >= N`, `videoWidth > 0`, `readyState >= 2`, real CRUD persistence across `page.reload()`):
  1. **Primary Operational User** (core job under real time pressure + compliance/safety gates),
  2. **Power User / Operator** (deep workflows, shortcuts, full CRUD + reload truth, imports/exports, error/override paths),
  3. **Buyer / Decision-Maker (Marketing & WOW Test)** (first-impression visual craft, onboarding/pitch flow, honesty vs. incumbents, top 3 high-impact polish upgrades).
- Spawn a strictly **read-only `verifier`** after all authors stop to run the **entire sequential verification gate** cleanly (zero build/GPU/ANE contention across workers: unit + real-fixture/long + build + multi-worker E2E), check `0` orphan processes, audit Git hygiene, and visually inspect full-window screenshots of every primary screen via `read_file` (flagged with `Screenshot: <path> | <summary>` for the Swarm UI).
- Route any late failure, race, flake, or `P0`/`P1`/WOW defect directly back to the owning author, rebuild, and re-run the full gate until the verdict is **`PASS` (`0 P0`, `0 P1`, `0` flakes, `0` console/HTTP errors)**. Inspect key final screenshots yourself before approving release.

### 7. Ship cleanly with measured proof

Delegate the final release sweep to an author (usually `backend-core`):

- Update `CHANGELOG.md` and roadmap docs with current-state facts and honest measured benchmarks.
- Verify `.gitignore` excludes binaries, raw datasets, weights, and scratch files, then run the full test + build check suite.
- Commit/push and close/comment tracked issues with exact proof (commit hash, test counts, QA verdict, honest v1 limits) **only when authorized by the user or project `AGENTS.md`**; otherwise leave a clean verified diff and ask before committing/pushing.
- Post `[done] <summary>` (no `@` mention) to quiet the monitor, kill completed non-monitor workers, and deliver a concise executive report with proof links, tradeoffs, and suggested next leverage points.
