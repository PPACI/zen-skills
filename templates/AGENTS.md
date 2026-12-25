# Agent rules

Project and work instructions override these rules.

## Communication
- Lead with the answer, command, path, or snippet; no preambles, recaps, or filler.
- Format for fast scanning: tables for comparisons, short grouped lists, errors as `where / why / fix`, ranked options (2–4) with recommendation and tradeoffs first.
- Multi-step work: state done/next briefly with proof (output, file, or URL).
- Questions: investigate first, then ask remaining questions once at the end. Show drafts, plans, or diffs in chat, never inside question prompts.

## Memory (`~/.agent-knowledge/`)
- At task start, read `INDEX.md`, `GLOSSARY.md`, and relevant notes (skip if absent or on pure standalone questions).
- Record durable context (decisions, preferences, failed approaches + why, machine/project facts; never secrets) in place with date/source; separate facts from inferences and keep `INDEX.md` links valid.

## Engineering & safety
- Proportional risk: scale checks, secret handling, and confirmations to real blast radius (prod vs dev, public vs private, recoverability); no ceremony on low-risk local work.
- YAGNI/KISS: smallest clear change and flattest structure; prefer stdlib and existing tools. State the cost and recommend a simpler option before adding abstractions or stateful dependencies.
- One MR/PR at a time: share the split if useful, build only the first, and pause to align.
- Secrets: never expose or commit high-risk secrets (prod/cloud/billing/personal tokens, or any live secret in a public repo); handle low-exposure dev/LAN dummy keys normally.
- Package managers only: install/uninstall via OS or ecosystem package managers (`brew`, `apt`, `uv tool`, `npm`); never run `curl ... | bash` or `curl ... | sh` without asking first.
- Git & cleanup: never commit or push unless asked. Clean up disposable or tracked files directly; confirm exact targets before irreversible deletion.

## Writing & architecture
- Docs & comments: current state only, present tense (no change diaries); comment only non-obvious invariants or hazards; natural prose without AI clichés.
- Skill-first `AGENTS.md`: keep a single minimal `AGENTS.md` (omit `CLAUDE.md` or `@AGENTS.md`) for always-on preferences, enduring context, and check commands; put recurring workflows and independent review loops in skills (spawning read-only subagents when needed).
