---
name: iterate-to-goal
description: Use when invoked via /iterate-to-goal, when solving an open-ended accuracy, performance, latency, model-selection, or algorithm problem where the best technical approach is unknown upfront. Defines an audited evaluation with tiered acceptance gates and a sealed holdout split, explores diverse candidates through a fast-to-full funnel, iterates with anti-gaming rules until gates pass, then simplifies via ablation before holdout validation.
---

# Iterate to goal

Replace ad-hoc tweaking and single-approach tunnel vision with an audited benchmark, hard acceptance gates, broad exploration, and disciplined iteration until the target threshold is crossed. Pairs cleanly with `/goal` for unattended multi-iteration runs.

## When to skip

Skip when the solution is deterministic, trivial to verify with a single unit test, or already locked by an existing design decision.

## Workflow

### 1. Define and audit the benchmark before coding

Lock the evaluation contract **before** implementing or tuning candidates:

- **Stratified, frozen splits (dev + sealed holdout)**:
  - Pick representative samples covering normal cases and known failure modes (never cherry-picked happy paths).
  - Split into a **Dev set (~70–80%)** for exploration and iteration, and a **Sealed Holdout set (~20–30%)** drawn from distinct time windows, sessions, files, or sources so there is no leakage. Never inspect or run the holdout during tuning.
  - When data is too small or comes from a single source to split cleanly, use non-overlapping segments when possible; otherwise mark the run explicitly as `dev-only (no unseen holdout)` and prefer architectural gains over multi-parameter tuning.
- **Tiered acceptance gates**:
  - **Tier 1 (blocking)**: primary quality metrics plus hard operational constraints (latency/throughput, memory, API cost ceiling, license). Every Tier 1 gate must pass to ship.
  - **Tier 2 (diagnostic / soft)**: secondary regimes, stretch scenarios, or breakdown metrics tracked for visibility without blocking primary work.
- **Tolerance boundaries**: state what error margin is acceptable for real use — and explicitly list where it is not.
- **Audit the harness first**: verify existing metrics do not unfairly penalize new paradigms, hide false positives inside aggregate counts, or conflate distinct operating regimes.
- **Independent sign-off**: if a read-only domain reviewer subagent exists, have it audit the metrics, edge cases, splits, and gates before the first run; otherwise confirm the gates with the user once upfront.

### 2. Run a 2-stage exploration funnel

Avoid spending hours integrating one hypothesis before testing whether a stronger paradigm exists.

1. **Broad candidate sweep**: include genuinely distinct approaches (different model families, input geometries, hardware runtimes, classical vs. learned methods, or multimodal models) — not just minor parameter tweaks of the status quo.
2. **Fast feasibility probes (kill dead ends in seconds)**: test risky or radically different ideas on 2–5 Dev samples first. Kill any candidate that misses a hard constraint (latency, cost, stability) by an order of magnitude and record the measured proof.
3. **Fast proxy shootout**: benchmark all surviving candidates on the same small representative Dev slice (`< 60 s` per run) to rank tradeoffs and expose runtime or hardware bottlenecks early.
4. **Sanity-check suspiciously strong scores**: whenever a proxy metric jumps unexpectedly, inspect raw outputs immediately to rule out false-positive inflation, metric bugs, or leakage before promoting the candidate.

### 3. Iterate end-to-end on Dev until gates pass

Promote the top 2–3 finalists into the real production pipeline and run the full frozen Dev benchmark:

- **Measure the baseline first** on the exact same audited harness.
- **One clear hypothesis per iteration**: log every run in a compact table (`Run | Change / hypothesis | Tier 1 metrics | Latency / cost | Verdict | Primary failure mode`).
- **Pivot on plateau**: if parameter or threshold tuning stalls for 2–3 iterations without closing the gap, stop micro-tuning (high risk of overfitting Dev) and pivot architecture, features, or post-processing.
- **Anti-Goodhart rules (non-negotiable)**:
  - Never silently lower a Tier 1 threshold or drop hard cases to make a run pass.
  - Only modify a benchmark metric if an independent audit proves a genuine measurement bug — then re-run the baseline on the corrected metric so comparisons stay apples-to-apples.

### 4. Simplify and ablate before unsealing holdout

Iteration naturally accumulates patches, fallback branches, and special-case thresholds — yet ~90% of the gain usually comes from ~10% of the design. Before shipping or touching Holdout, **prune the winning solution down to its simplest robust core**:

- **Audit every added rule**: list every heuristic, post-processing stage, and magic constant introduced during Step 3 and flag anything tailored to a specific Dev case or benchmark threshold.
- **Strip benchmark-coupled workarounds**: delete rules shaped around harness edges or single-sample quirks; replace ad-hoc thresholds with smooth, domain-general invariants.
- **Run a subtraction / ablation pass on Dev**: remove dead code, merge duplicated logic into single helpers, and drop redundant stages or marginal heuristics one group at a time. Re-run Dev after pruning — keep any simplification that maintains all Tier 1 gates (preferring fewer moving parts over `+0.1%` Dev micro-gains).
- **Log the simplified finalist**: record net lines removed and before/after Dev metrics so you graduate the leanest, most generalizable architecture to Holdout.

### 5. Unseal holdout, verify qualitatively, and ship

Passing Dev numeric gates is necessary, not sufficient:

- **One-shot holdout graduation**: only after a finalist passes all Tier 1 gates on Dev, run it **once** on the Sealed Holdout set and compare the Dev-to-Holdout gap.
  - If it passes Tier 1 on Holdout with a small gap, proceed to qualitative inspection.
  - If it passes Dev but fails Holdout (or shows a sharp drop), treat it as **overfitting**: do not tune directly against Holdout. Strip brittle sample-specific heuristics in favor of structural fixes; if you must inspect Holdout failures to diagnose, retire that split into Dev and draw a fresh unseen Holdout before re-validating.
- **Direct inspection on worst cases**: generate concrete inspection artifacts (rendered frames, diffs, error slices, edge-case outputs) for the hardest samples and inspect them directly.
- **Independent final review**: if a read-only domain reviewer exists, send it the Dev + Holdout run table and worst-case artifacts for a final `SHIP / REVISE` verdict before integrating into production.
- **Record durable findings**: save the final benchmark table and the measured reasons rejected approaches failed so future sessions do not re-test dead ends.
