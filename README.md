# zen-skills

**Calm, opinionated `AGENTS.md` rules and domain [Agent Skills](https://agentskills.io) for Antigravity, Claude Code, and Codex.**

Core behavior lives as a minimal, modular `AGENTS.md` template (zero startup tool calls, ~430 tokens total) for always-on preferences and context. Recurring workflows and independent review loops live as optional, skill-first plugins that load only when needed.

```text
zen-skills
│
├── templates/AGENTS.md     paste in full or pick the sections you want
│   ├── Communication           answer first, scannable, ranked options, batched questions
│   ├── Memory                  shared local agent memory (~/.agent-knowledge/)
│   ├── Engineering & safety    proportional risk, YAGNI, one MR at a time, risk-based secrets
│   └── Writing & architecture  present-tense docs, useful comments, skill-first AGENTS.md
│
└── plugins/                optional domain add-ons
    ├── zen-agents          build-my-team     audit history to design and tune a skill-first team
    │                       improve-skill     evidence-based post-run skill retrospective loop
    │                       ask-the-council   dynamic multi-agent council for open problems
    │                       iterate-to-goal   explore, gate, ablate, and prove solutions on a sealed holdout
    │                       ship-a-product    critique, map, swarm, simulate users, and ship without slop
    │                       challenge-my-code adversarial failure-mode QA, bugfix, and parallel test-hardening swarm
    │                       prep-the-pitch    code-grounded domain training, demo script, and buyer objection playbook
    │                       run-growth-loop   autonomous telemetry, 4-agent diagnosis, self-improvement, and QA loop
    └── zen-design          map-the-ux        design actor-driven screen maps, flows, and anti-sprawl boundaries
                            pitch-me-ui       multi-variant UI prototypes judged by independent reviewers
                            review-ui         platform-split UI review via ephemeral read-only subagent
                            review-video      telemetry-backed video QA via ephemeral read-only subagent
                            reduce-cognitive-load audit and lower extraneous load across UIs, diagrams, and videos
                            show-dont-tell    replace explanatory prose and detached keys with direct visual/diegetic proof
                            test-the-ux       real-browser Playwright E2E invariant review for live web apps
                            publish-an-epub   compile Ligne Claire illustrated Apple Books EPUB 3 guides for iPad
```

## Quick start

### 1. Global rules (`AGENTS.md`)

Copy [templates/AGENTS.md](templates/AGENTS.md) (in full, or pick only the `##` sections you want) into your global agent instructions file:

| Harness | Global file |
| --- | --- |
| Antigravity | `~/.gemini/config/AGENTS.md` |
| Claude Code | `~/.claude/CLAUDE.md` |
| Codex | `~/.codex/AGENTS.md` |

| Section | What it changes |
| --- | --- |
| **Communication** | Answer or command first, tables and short grouped lists over paragraphs, ranked options with tradeoffs, brief progress with proof, batched questions. |
| **Memory** | Agent reads and maintains `~/.agent-knowledge/`, a local folder of linked Markdown notes shared across harnesses. |
| **Engineering & safety** | Risk-proportional checks and secret handling, smallest clear change, one MR/PR at a time, stdlib first, no unrequested commits. |
| **Writing & architecture** | Present-tense docs without change diaries, comments for invariants/hazards only, natural prose without AI clichés, minimal skill-first `AGENTS.md`. |

### 2. Optional domain plugins

Install only the add-ons you need:

- **Antigravity**: clone this repo and symlink plugins into `~/.gemini/config/plugins/`:

  ```bash
  git clone https://github.com/PPACI/zen-skills.git ~/Code/zen-skills
  mkdir -p ~/.gemini/config/plugins
  ln -sfn ~/Code/zen-skills/plugins/zen-agents ~/.gemini/config/plugins/zen-agents
  ```

- **Claude Code**:

  ```bash
  claude plugin marketplace add PPACI/zen-skills
  claude plugin install zen-agents@zen-skills
  ```

- **Codex**:

  ```bash
  codex plugin marketplace add PPACI/zen-skills
  codex plugin add zen-agents@zen-skills
  ```

- **Other agents**: install skills directly without the plugin system:

  ```bash
  npx skills add PPACI/zen-skills -g
  ```

**Updates.** Plugins have no pinned version, so updates follow the latest commit (`git pull` for symlinked Antigravity plugins, `claude plugin marketplace update zen-skills` or auto-update for Claude Code, `codex plugin marketplace upgrade zen-skills` for Codex).

## Domain skills

| Plugin | Skill | Loads when | What changes |
| --- | --- | --- | --- |
| zen-agents | [build-my-team](plugins/zen-agents/skills/build-my-team/SKILL.md) | Designing or tuning skills & agents | Mines months of local conversation history to propose a skill-first setup (portable skills spawning read-only subagents for independent review; private project agents only when warranted), turns feedback and A/B outcomes into generalized rules, propagates across siblings, and prunes bloat. |
| zen-agents | [improve-skill](plugins/zen-agents/skills/improve-skill/SKILL.md) | Post-run skill retrospective | Inspects live idle subagents and transcripts after exercising a skill, separates reproduced bugs and verified facts from guesses, and proposes minimal high-signal updates to `SKILL.md`, `scripts/`, and `references/`. |
| zen-agents | [ask-the-council](plugins/zen-agents/skills/ask-the-council/SKILL.md) | Debating open problems | Dynamically casts 5 orthogonal subagent personas (`model: inherit`, read-only tools + web), runs blind Round 1 proposals, anonymized cross-examination, and up to 10 delta-only crux-escalation rounds with auto-stop on convergence or clean deadlock, leaving seats live for follow-up steering. |
| zen-agents | [iterate-to-goal](plugins/zen-agents/skills/iterate-to-goal/SKILL.md) | Open-ended accuracy/perf/model problems | Locks an audited evaluation, tiered pass/fail gates, and a sealed holdout split before coding, filters diverse approaches via a fast-to-full funnel, iterates with anti-Goodhart rules, simplifies via ablation on Dev, and validates generalization and worst-case outputs before shipping. |
| zen-agents | [ship-a-product](plugins/zen-agents/skills/ship-a-product/SKILL.md) | Autonomous end-to-end product shipping | Pairs adversarial domain/business and innovation critics with `map-the-ux`, locks a tracked Epic roadmap, launches an ownership-safe parallel swarm with Contract-First Phase A QA, invokes `challenge-my-code` for adversarial failure-mode hardening, runs live 3-persona browser simulation until `0 P0/P1`, and ships with measured proof and zero slop. |
| zen-agents | [challenge-my-code](plugins/zen-agents/skills/challenge-my-code/SKILL.md) | Hardening code before launch, live events, or long loops | Spawns read-only test architect and adversarial chaos/operator QA critics to anticipate real failure modes, fixes audited P0/P1 bugs on disjoint tracks, builds fast parallel unit/chaos, real-fixture pipeline, and multi-worker E2E suites with peer-to-peer bug routing, and signs off via an independent full-gate verifier. |
| zen-agents | [prep-the-pitch](plugins/zen-agents/skills/prep-the-pitch/SKILL.md) | Preparing product demos & sales enablement | Audits verbatim UI labels and routes, consults a read-only domain practitioner/buyer critic, and builds a domain-decoded sales playbook with stakeholder/compliance maps, widget-by-widget demo script, help-UX credibility rules, buyer objections, and co-design closing questions. |
| zen-agents | [run-growth-loop](plugins/zen-agents/skills/run-growth-loop/SKILL.md) | Autonomous content-growth & factory loops | Runs a workspace-configured 5-phase loop (live telemetry harvest, 4-agent anti-bias council, bounded skill/ops self-improvement with polite-perfect rubric checks, delegated production with read-only QA, scheduling, cleanup, and meta-skill retrospective proposals). |
| zen-design | [map-the-ux](plugins/zen-design/skills/map-the-ux/SKILL.md) | Structuring multi-screen apps and flows | Maps actors × operating moments and attention budgets into a minimal Hub + 3–6 screen architecture, designs closed cross-screen evidence loops (Zero Dead Pixels, time-budget separation, Data-by-Reference AI canvases), and stress-tests hard cuts via independent read-only critique before `pitch-me-ui`. |
| zen-design | [pitch-me-ui](plugins/zen-design/skills/pitch-me-ui/SKILL.md) | Designing screens or key UI assets | Generates 2–3 genuinely distinct prototype variants (rendered HTML mockups or generated images), delegates blind selection to independent read-only UI (`review-ui`) and domain reviewers, implements the winner, and verifies interactive feedback, viewport stability, and reversibility live. |
| zen-design | [review-ui](plugins/zen-design/skills/review-ui/SKILL.md) | Auditing UI code, screens, or mockups | Loads platform-split directives (`core` + `web`, `mobile`, and/or `macos`) plus `reduce-cognitive-load` and `show-dont-tell` rubrics, and dynamically spawns a strictly read-only UI/UX and microcopy reviewer subagent (Standard Audit or Blind Jury mode) with zero native agent file. |
| zen-design | [review-video](plugins/zen-design/skills/review-video/SKILL.md) | Auditing rendered videos or clips | Runs deterministic `ffprobe`/`ffmpeg` cadence, loudness, keyframe, and `9:16` safe-zone telemetry (`scripts/inspect_video.py`), loads core + `reduce-cognitive-load` + `show-dont-tell` + optional vertical/project rubrics, and dynamically spawns a strictly read-only video critic subagent (Standard Audit or Pairwise A/B mode). |
| zen-design | [reduce-cognitive-load](plugins/zen-design/skills/reduce-cognitive-load/SKILL.md) | Auditing or reducing cognitive load, crowding, or visual clutter | Scores extraneous cognitive load (`0–100`: Airy / Clean / Moderate / Overloaded) using peer-reviewed science (Sweller, Cowan, Bouma/Pelli, Purchase/Ware/Huang, Tufte, Hick-Hyman, Mayer) across UIs, diagrams/graphs, and videos, and prioritizes highest-ROI subtractions and spacing fixes. Shares `references/rubric.md` with `review-ui` and `review-video`. |
| zen-design | [show-dont-tell](plugins/zen-design/skills/show-dont-tell/SKILL.md) | Replacing explanatory prose with direct visual or diegetic proof | Audits Tell-vs-Show smells on a 4-level Encoding Ladder (`L0–L3`) using cited cognitive, visualization, HCI, diegetic-UI, film, and narrative literature (Chekhov, Lubbock, Booth, McCloud, Mackendrick/Hitchcock, Bertin, Larkin & Simon, Paivio, Treisman/Healey, Cleveland & McGill, Munzner, Shneiderman, Hutchins–Hollan–Norman, Fagerholt & Lorentzon, Tufte, Few, Chandler & Sweller, Kalyuga, Morkes & Nielsen, Mayer) across UIs, diagrams, videos, and guides. Shares `references/rubric.md` with `review-ui` and `review-video`. |
| zen-design | [test-the-ux](plugins/zen-design/skills/test-the-ux/SKILL.md) | Verifying live web apps in a real browser | Runs an isolated real-Chrome Playwright E2E invariant review (`channel: 'chrome'`, fail-fast console/network spy, decoded media & scrub sync, entity continuity, full CRUD reload persistence, WCAG selector parity, and direct visual screenshot inspection) and leaves a permanent regression gate. |
| zen-design | [publish-an-epub](plugins/zen-design/skills/publish-an-epub/SKILL.md) | Publishing illustrated iPad EPUB 3 guides | Locks a cohesive Ligne Claire Éditoriale cover, sequentially generated and visually inspected Nano Banana plates, and a validated Apple Books EPUB 3 bundle with serif/sans editorial CSS. |

## How it fits with work instructions

```text
chat  >  project / work AGENTS.md  >  zen rules
```

Paste the sections you want at the end of your work `AGENTS.md` (with the precedence line at the top), and work rules win on any conflict.

## Packaging

| File | Read by |
| --- | --- |
| `templates/AGENTS.md` | Copied or symlinked into global agent instructions |
| `.claude-plugin/marketplace.json` | Claude Code |
| `.agents/plugins/marketplace.json` | Codex |
| `plugins/<name>/plugin.json` | Antigravity, Codex, and [Agent Plugins 1.0](https://agent-plugins.org) clients |
| `plugins/<name>/skills/` | Everyone |

## Checks

Authoring rules and validation commands live in [AGENTS.md](AGENTS.md).
