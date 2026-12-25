# Council protocol templates

Verbatim charter, round output schemas, digest rules, and dossier structure for `ask-the-council`.

## Council Charter (include in Round 1 prompt)

Give every seat the **Brief**, its **Dynamic Persona** (perspective, optimization target, horizon, signature knife), and these charter rules:

- **Read-only deliberation**: use web search, file reads, and read-only commands/calculations freely to verify claims and cite concrete source identifiers (URLs, CVEs, paper/doc titles, or file paths); target 1–3 focused searches per round aligned to your lens rather than broad overlapping queries. Never edit workspace files, commit, or trigger external side effects unless the user explicitly requested an implementation bake-off.
- **Non-convergence is success**: exposing an irreducible tradeoff or missing experiment beats a mushy consensus.
- **No flattery or hybrid-washing**: skip praise; never propose "combine A and B" unless you prove the hybrid avoids inheriting both downsides.
- **Argue honestly, flip if broken**: advocate from your persona's lens, but mark `Flipped` or cut confidence if another seat breaks your core bet.
- **Hard cap**: max ~180 words per round.

## Round 1 output format (blind proposals, max ~180 words)

```text
Position: <1-2 sentences, concrete stance or proposal>
Core bet: <the #1 assumption or mechanism this rests on>
Own weakness: <honest failure mode of your own position>
Evidence: <URLs, file paths, or checks run; or "reasoning only">
Confidence: <0-100>%
```

## Round 2 digest & output format (anonymized cross-examination, max ~180 words)

Strip persona titles so seats see only `Seat A`, `Seat B`, etc. Include cited source identifiers and a short **Shared Verified Facts** line for any claim already confirmed by multiple seats. Instruct seats not to re-search confirmed facts unless contesting them, and instead spend tool calls on new angles from their lens.

```text
Steelman: <strongest load-bearing point from another seat, citing Seat letter>
Hardest attack: <sharpest flaw or hidden assumption in another seat, citing Seat letter>
Shift: <Held | Updated | Flipped> — <1-sentence reason>
New evidence: <fresh web/file/check evidence, or "none">
Updated position & confidence: <1 sentence> (<0-100>%)
Top crux: <single empirical test, data point, or value choice that would settle the split>
```

## Rounds 3–10 digest & output format (delta-only crux escalation, max ~160 words)

Never re-paste full earlier rounds. Send a **delta-only digest** containing:
- **Shared Verified Facts**: only claims independently confirmed by ≥2 seats (seats should not re-search these unless contesting them).
- **Prior-round deltas**: 1–2 lines per seat for what shifted, including new single-seat claims still fair game for rival audit.
- **Active unresolved cruxes**: the 1–2 concrete splits still open.

Enforce **New Evidence or Pass**: if a seat's stance was not broken and it has no new angle, it replies with one line (`Pass (standing pat at <X>%).`). Otherwise require fresh external evidence, a concrete counterexample/mechanism, or a `>10%` shift in this exact format:

```text
Camp / stance: <1 sentence naming which side/option you currently hold>
Shift: <Held | Updated | Flipped | Pass> — <1-sentence reason>
New evidence or counterexample: <fresh source/check or concrete break; do not re-search verified facts>
Confidence: <0-100>% (in your current stance)
Remaining crux: <what is still unresolved, or "none">
```

## Council Dossier checklist

Keep the chat response crisp and scannable. For runs of 5+ rounds with heavy citations, optionally write the full round-by-round log to a scratch/artifact file and link it.

Always include:
- **Verdict & agreement meter**: rounds run, stop reason, final camp split, total flips, and per-camp confidence (avoid averaging confidence across incompatible stances; e.g. `Stopped Round 4/10 · Verified convergence 4–1 · 1 flip, 4 updates · Majority conf 50–75%`).
- **Seat table (personas revealed)**: `Seat | Dynamic persona | R1 -> Final conf | Shift | Core stance`.
- **What survived critique**: claims or options backed by cross-seat support or verified evidence.
- **Unresolved cruxes**: exact disagreements that did not converge, paired with the concrete test, measurement, or value choice that settles each.
- **Wildcard gems**: high-upside minority ideas worth preserving even if they lost the vote.
- **Key sources**: deduplicated URLs, file paths, or checks cited by seats.
