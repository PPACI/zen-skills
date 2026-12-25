# Autonomous Product Swarm Playbook

Reference checklist for `ship-a-product`. Load this before launching the swarm and before signing off on Phase B QA.

## 1. File-Ownership Partitioning (Prevent Merge Collisions)

When workers share a workspace (`workspace:"inherit"`) or work across parallel branches (`workspace:"share"`):

- Assign **explicit exclusive ownership** of files/directories in every worker brief and list forbidden paths explicitly.
- Designate **one** worker (typically `backend-core`) as the sole owner of shared manifests and registration files (`Cargo.toml` / `package.json`, `main.*`, root router) and forbid other workers from touching them directly.
- Forbid parallel authors from running `git commit` until the final release pass when sharing a single working copy (prevents `.git/index.lock` races).
- Never commit raw media, datasets, model weights, or runtime DB churn; store bulk assets outside Git and verify `.gitignore` before staging.

## 2. Two-Phase Independent QA Protocol

### Phase A — Early Contract Audit (while authors build)
`qa-reviewer` audits every schema/API contract posted on the board for:
- Exact field-name parity between backend responses and frontend consumers (prevents `NaN`, `undefined`, and crash-on-wrapper bugs).
- Domain statistical/safety invariants (sample-size locks, confidence intervals, significance tests, directional wording, role/permission isolation).
- Universal **Click-to-Evidence** IDs on every aggregated bucket or chart point.
- Persistence survival across restarts for every user action button (`Save`, `Lock`, `Override`, `Export`).

### Phase B — Live 3-Persona Browser Simulation (after integration)
`qa-reviewer` launches the real compiled app and exercises every route in a real browser at target viewport(s):

| Persona | What it simulates | Hard failure triggers (`P0`/`P1`) |
| --- | --- | --- |
| **1. Operational User** | Core workflow under real time/attention pressure, safety/compliance boundaries, primary glanceable view. | Slow/cluttered glance view, inverted or uncalibrated alerts, compliance/isolation leak (e.g. forbidden network request or media tag), broken live controls. |
| **2. Power User / Operator** | Multi-item library, deep editing/validation shortcuts, imports/exports, filters, diff/audit drawers, undo/reversibility. | Blank-screen crash on mutation, `NaN`/broken metric, dead filter or fake placeholder, text clipping/overlap, raw internal keys or mixed languages. |
| **3. Buyer / Decision-Maker** | First-impression pitch test vs. category incumbents, guided demo/pitch mode, visual craft, data honesty. | Feels like a generic AI wrapper, dead whitespace `> 40%`, defensive/reassuring microcopy, ungrounded AI claims without clickable proof, unverified synthetic demos disguised as measured data. |

Required Phase B output from `qa-reviewer`:
1. Full-window screenshots of every primary screen, each inspected via `read_file`.
2. Verdict: `PASS` or `NEEDS FIXES`.
3. Priority table: `Severity (P0/P1/P2) | Owner | Location | Failure | Concrete Fix`.
4. **Pitch & WOW Score (`X/10`) + Top 3 High-Impact Polish Upgrades** (concrete changes that turn a functional app into a flagship product).

Do not ship until a re-verification round returns **`PASS` with `0 P0` and `0 P1`**.

## 3. Honest ML / Data Sub-Track Rules (When Applicable)

When a product track includes training, fine-tuning, or data evaluation:
- Download or curate diverse multi-source test samples outside Git and freeze a **strictly unseen sealed holdout split** before training/tuning.
- Benchmark the custom model side-by-side against the baseline on the sealed holdout (latency/throughput + primary precision/recall + false-positive modes).
- Report wins **and** honest limitations in `benchmarks/.../RESULTS.md`; prefer a hybrid deployment (each model doing what it objectively won) over hiding weak classes.

## 4. Final Release Checklist

- [ ] All automated test suites and production builds pass (`0` failures, `0` build errors).
- [ ] Phase B live browser QA passed (`0 P0`, `0 P1`) and coordinator visually inspected key final screenshots.
- [ ] Zero binary media, weights, secrets, or stray scratch files staged in Git.
- [ ] `CHANGELOG.md` and roadmap/issue tracker updated with commit hash, test counts, QA verdict, and honest v1 limits (commit/push only if authorized).
- [ ] Board closed cleanly (`[done] ...` without `@` to quiet monitor; idle finished workers cleaned up).
