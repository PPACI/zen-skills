---
name: ask-the-council
description: Use when invoked via /ask-the-council, when the user asks to convene a council (or "neon council"), run a multi-agent debate, stress-test an open problem from competing perspectives, measure degree of agreement or non-convergence, or explore unconventional ideas through dynamically cast subagent personas.
---

# Ask the council

Run an adaptive multi-agent council over an open problem, tradeoff, diagnosis, or creative brief. Seats are cast dynamically when invoked, keep their own context across rounds, can use tools and the internet for live evidence, and treat clean non-convergence as a first-class outcome.

Read [references/protocol-templates.md](references/protocol-templates.md) before launching Round 1 for the verbatim Council Charter, Round 1/2/3+ output schemas, digest rules, and Council Dossier checklist.

## Defaults and dials

Infer dials from the request unless the user overrides them:

| Dial | Default | Overrides |
| --- | --- | --- |
| **Seats** | `5` | `3` (quick), `5` (standard), `7` (wide exploration) |
| **Model** | `inherit` | `flash` for cheap high-fan-out brainstorming |
| **Rounds** | `up to 10` (auto-stops early) | Explicit lower cap (e.g. `3 rounds`) |
| **Tools** | Full read/search/internet (`TypeName: "self"`) | `brief-only` (no tools) when user wants fast pure reasoning |
| **Mode** | Auto-inferred | `decide`, `diverge`, `red-team`, `diagnose` |

- **`decide`** (architecture, strategy, tradeoffs): cast seats around the real tensions of the decision plus at least one contrarian and one orthogonal wildcard.
- **`diverge`** (ideation, innovation, open problems): bias heavily toward unexpected, randomized, cross-disciplinary personas; suppress premature consensus and preserve weird high-upside ideas.
- **`red-team`** (stress-test a plan, spec, or codebase): cast targeted attackers (failure modes, complexity, incentives/UX, edge cases) plus one defender; output severity-ranked breaks.
- **`diagnose`** (competing root causes, open research): assign each seat a distinct hypothesis or investigation track so seats bring asymmetric evidence from files, commands, or web search.

## Protocol

### 1. Frame and dynamically cast the council

1. Distill the topic into a neutral 5–10 line **Brief** (facts, constraints, what is genuinely open). Strip your own preference from the brief.
2. **Cast all seats fresh at invocation time**—never reuse a canned roster or generic clichés ("The Pragmatist", "The Visionary", "The Skeptic").
3. Draw a quick random seed (`python3 -c "import random; print([random.randint(1, 100) for _ in range(5)])"`) to avoid LLM mode collapse and vary each seat across four axes: **Perspective / discipline**, **Optimization target**, **Time horizon / scale**, and **Signature knife** (the exact blind spot this seat challenges).
4. **Orthogonality check**: verify no two seats share an optimization target, at least two hold opposing priors, and at least 1–2 seats (3+ in `diverge`) are genuinely unexpected cross-domain wildcards.
5. Assign neutral labels (`Seat A`..`Seat E`) and keep persona names hidden from *other* seats during debate.

### 2. Run rounds (1 → up to 10)

- **Round 1 (Blind proposals)**: launch all seats concurrently with `invoke_subagent` (`TypeName: "self"`, `Model: "inherit"`, `Role: "Seat A — <short dynamic persona>"`), sending the Brief, Dynamic Persona, Council Charter, and Round 1 schema from [references/protocol-templates.md](references/protocol-templates.md).
- **Async barrier rule**: subagents wake the coordinator individually. Wait until all `N` seats reply before advancing a round (note if a seat fails or stalls). On partial wakeups, output at most one terse status line (e.g. `Round 1: 3/5 received.`) and call no tools until the remaining seats arrive.
- **Anti-groupthink guard**: if Round 1 returns unanimous agreement, spawn 1 fresh Contrarian seat (or task the lowest-confidence seat) to hunt counter-evidence before proceeding.
- **Round 2 (Anonymized cross-examination)**: reuse each seat's `conversationId` via `send_message` in parallel with the anonymized Round 1 digest, cited source identifiers, and Round 2 schema.
- **Rounds 3–10 (Delta-only crux escalation)**: send only the 2-seat **Shared Verified Facts**, prior-round deltas, and 1–2 active cruxes; enforce **New Evidence or Pass** (`Pass (standing pat at <X>%).`).

### 3. Automatic stop conditions

10 rounds is a ceiling, not a quota. Stop as soon as any condition triggers:

1. **Verified convergence**: ≥80% of seats align on either a single recommendation or a clean constraint-driven split (mapping each option to explicit conditions) *and* survived at least one adversarial critique round without an unresolved fatal flaw.
2. **Clean non-convergence (deadlock)**: 2 consecutive rounds produce zero position flips, no confidence swing `>10%`, and no new evidence — or ≥80% of seats output `Pass`.
3. **Ceiling reached**: Round 10 finishes.

### 4. Synthesize and keep seats live

Deliver the **Council Dossier** using the checklist in [references/protocol-templates.md](references/protocol-templates.md). Leave all councilor subagents **idle** (do not kill them) so the user can challenge any seat, inject a new constraint, or run extra rounds directly via `send_message`.
