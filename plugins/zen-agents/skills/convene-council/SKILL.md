---
name: convene-council
description: Use when the user asks to convene a council (or "neon council"), run a multi-agent debate, stress-test an open problem from competing perspectives, measure degree of agreement or non-convergence, or explore unconventional ideas through dynamically cast subagent personas.
---

# Convene council

Run an adaptive multi-agent council over an open problem, tradeoff, diagnosis, or creative brief. Seats are cast dynamically when invoked, keep their own context across rounds, can use tools and the internet for live evidence, and treat clean non-convergence as a first-class outcome.

## Defaults and dials

Infer dials from the request unless the user overrides them:

| Dial | Default | Overrides |
| --- | --- | --- |
| **Seats** | `5` | `3` (quick), `5` (standard), `7` (wide exploration) |
| **Model** | `inherit` | `flash` for cheap high-fan-out brainstorming |
| **Rounds** | `up to 10` (auto-stops early) | Explicit lower cap (e.g. `3 rounds`) |
| **Tools** | Full read/search/internet (`TypeName: "self"`) | `brief-only` (no tools) when user wants fast pure reasoning |
| **Mode** | Auto-inferred | `decide`, `diverge`, `red-team`, `diagnose` |

### Modes

- **`decide`** (architecture, strategy, tradeoffs): cast seats around the real tensions of the decision plus at least one contrarian and one orthogonal wildcard.
- **`diverge`** (ideation, innovation, open problems): bias heavily toward unexpected, randomized, cross-disciplinary personas; suppress premature consensus and preserve weird high-upside ideas.
- **`red-team`** (stress-test a plan, spec, or codebase): cast targeted attackers (failure modes, complexity, incentives/UX, edge cases) plus one defender; output severity-ranked breaks.
- **`diagnose`** (competing root causes, open research): assign each seat a distinct hypothesis or investigation track so seats bring asymmetric evidence from files, commands, or web search.

## Protocol

### 1. Frame and dynamically cast the council

1. Distill the topic into a neutral 5–10 line **Brief** (facts, constraints, what is genuinely open). Strip your own preference from the brief.
2. **Cast all seats fresh at invocation time**—never reuse a canned roster or generic clichés ("The Pragmatist", "The Visionary", "The Skeptic").
3. To guarantee genuine surprise and avoid LLM mode collapse, draw a quick random seed or dice roll before inventing the personas (`python3 -c "import random; print([random.randint(1, 100) for _ in range(5)])"`) and use it to vary each seat across four axes:
   - **Perspective / discipline**: domain stakeholder, adjacent field, outsider, or inverted-constraint thinker.
   - **Optimization target**: the concrete metric, constraint, or failure mode this seat cares about most.
   - **Time horizon / scale**: e.g., 48-hour test, production year-2 maintenance, 100x scale, or 10-year durability.
   - **Signature knife**: the exact blind spot or unspoken assumption this seat is primed to challenge.
4. **Orthogonality check**: before launching Round 1, verify that:
   - No two seats share the same optimization target.
   - At least two seats hold opposing priors so real friction exists.
   - At least 1–2 seats (3+ in `diverge` mode) are genuinely unexpected or cross-domain wildcards.
5. Assign neutral anonymization labels (`Seat A`..`Seat E`). Keep persona names hidden from *other* seats during debate so agents argue on substance rather than title prestige.

### 2. Round 1 — Blind proposals and independent research

Launch all seats concurrently with `invoke_subagent` (or the harness subagent equivalent): `TypeName: "self"`, `Model: "inherit"`, distinct `Role` (e.g. `Seat A — <short dynamic persona>`).

Give every seat the **Brief**, its **Dynamic Persona** (perspective, optimization target, horizon, signature knife), and the **Council Charter**:

- **Read-only deliberation**: use web search, file reads, and read-only commands/calculations freely to verify claims and cite concrete source identifiers (URLs, CVEs, paper/doc titles, or file paths); target 1–3 focused searches per round aligned to your lens rather than broad overlapping queries. Never edit workspace files, commit, or trigger external side effects unless the user explicitly requested an implementation bake-off.
- **Non-convergence is success**: exposing an irreducible tradeoff or missing experiment beats a mushy consensus.
- **No flattery or hybrid-washing**: skip praise; never propose "combine A and B" unless you prove the hybrid avoids inheriting both downsides.
- **Argue honestly, flip if broken**: advocate from your persona's lens, but mark `Flipped` or cut confidence if another seat breaks your core bet.
- **Hard cap**: max ~180 words per round.

Require this exact Round 1 output:

```text
Position: <1-2 sentences, concrete stance or proposal>
Core bet: <the #1 assumption or mechanism this rests on>
Own weakness: <honest failure mode of your own position>
Evidence: <URLs, file paths, or checks run; or "reasoning only">
Confidence: <0-100>%
```

**Async barrier rule:** subagents finish asynchronously and wake the coordinator individually. Wait until all `N` seats reply before advancing a round (note explicitly if a seat fails or stalls). On partial wakeups, output at most one terse status line (e.g. `Round 1: 3/5 received.`) and call no tools until the remaining seats arrive.

**Anti-groupthink guard:** if Round 1 returns unanimous agreement across all seats, spawn 1 fresh Contrarian seat (or task the lowest-confidence seat) specifically to hunt counter-evidence and try to dismantle the consensus before proceeding.

### 3. Round 2 — Anonymized cross-examination

Strip persona titles so seats only see `Seat A`, `Seat B`, etc. Send the compact Round 1 digest — including cited source identifiers and a short **Shared Verified Facts** line for any claim already confirmed by multiple seats — to every existing seat in parallel via `send_message` (reusing each seat's `conversationId` so it keeps its prior memory). Instruct seats not to re-search confirmed facts unless contesting them, and instead spend tool calls on new angles from their lens.

Require this exact Round 2 output (max ~180 words):

```text
Steelman: <strongest load-bearing point from another seat, citing Seat letter>
Hardest attack: <sharpest flaw or hidden assumption in another seat, citing Seat letter>
Shift: <Held | Updated | Flipped> — <1-sentence reason>
New evidence: <fresh web/file/check evidence, or "none">
Updated position & confidence: <1 sentence> (<0-100>%)
Top crux: <single empirical test, data point, or value choice that would settle the split>
```

### 4. Rounds 3–10 — Crux escalation ("New evidence or pass")

Keep context lean: send a **delta-only digest** containing:
- **Shared Verified Facts** (only claims independently confirmed by ≥2 seats; seats should not re-search these unless contesting them).
- **Prior-round deltas** (1–2 lines per seat for what shifted, including new single-seat claims still fair game for rival audit).
- **Active unresolved cruxes** (the 1–2 concrete splits still open).

Never re-paste full earlier rounds. Enforce **New Evidence or Pass** on Rounds 3+: if a seat's stance was not broken and it has no new angle, it should reply with one line (`Pass (standing pat at <X>%).`). Otherwise require fresh external evidence, a concrete counterexample/mechanism, or a `>10%` shift in this exact format (max ~160 words):

```text
Camp / stance: <1 sentence naming which side/option you currently hold>
Shift: <Held | Updated | Flipped | Pass> — <1-sentence reason>
New evidence or counterexample: <fresh source/check or concrete break; do not re-search verified facts>
Confidence: <0-100>% (in your current stance)
Remaining crux: <what is still unresolved, or "none">
```

### 5. Automatic stop conditions

10 rounds is a ceiling, not a quota. Stop as soon as any condition triggers:

1. **Verified convergence**: ≥80% of seats (e.g. 4 of 5) align on either a single recommendation or a clean constraint-driven split (mapping each option to explicit conditions) *and* survived at least one adversarial critique round without an unresolved fatal flaw.
2. **Clean non-convergence (deadlock)**: 2 consecutive rounds produce zero position flips, no confidence swing `>10%`, and no new evidence — or ≥80% of seats output `Pass`.
3. **Ceiling reached**: Round 10 finishes.

### 6. Synthesize the Council Dossier

Keep the chat response crisp and scannable. For runs of 5+ rounds with heavy citations, optionally write the full round-by-round log to a scratch/artifact file and link it.

Always include:

- **Verdict & agreement meter**: rounds run, stop reason, final camp split, total flips, and per-camp confidence (avoid averaging confidence across incompatible stances; e.g. `Stopped Round 4/10 · Verified convergence 4–1 · 1 flip, 4 updates · Majority conf 50–75%`).
- **Seat table (personas revealed)**: `Seat | Dynamic persona | R1 -> Final conf | Shift | Core stance`.
- **What survived critique**: claims or options backed by cross-seat support or verified evidence.
- **Unresolved cruxes**: exact disagreements that did not converge, paired with the concrete test, measurement, or value choice that settles each.
- **Wildcard gems**: high-upside minority ideas worth preserving even if they lost the vote.
- **Key sources**: deduplicated URLs, file paths, or checks cited by seats.

Leave all councilor subagents **idle** after presenting the dossier (do not kill them) so the user can challenge any seat, inject a new constraint, or run extra rounds directly via `send_message`.
