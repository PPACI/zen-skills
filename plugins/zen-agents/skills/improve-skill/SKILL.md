---
name: improve-skill
description: Use when invoked via /improve-skill or after a real session that exercised a skill (especially with subagents) to run a fast positive feedback loop: inspect subagent transcripts, ask active idle subagents for concise retrospectives, separate measured bugs/facts from guesses, and propose minimal, high-signal updates to SKILL.md, scripts/, and references/.
---

# Improve skill (post-run feedback loop)

Tight, evidence-based retrospective loop for sharpening an **existing skill** after real-world execution. (For discovering new workflows across weeks/months or designing/tuning a skill-first team, use `build-my-team` instead.)

## Workflow

1. **Identify the target skill and session evidence**
   - Confirm which skill (`SKILL.md`, `scripts/`, `references/`) was exercised during this session.
   - Run `manage_subagents` (`Action: "list"`) to gather active subagent IDs, states, and transcript paths (`transcript.jsonl`).

2. **Collect subagent retrospectives (live + transcripts)**
   - **Active `idle` subagents:** send a concise parallel `send_message` asking for 5–8 evidence-backed bullets only (no re-running tools):
     - Commands, flags, selectors, or routes that worked reliably (exact strings).
     - Failures, stalls, timeouts, wrong outputs, or workarounds hit (with root cause if seen).
     - High-leverage improvements to `scripts/` or `SKILL.md` that would cut friction or prevent the same miss next time.
   - **Stopped/killed subagents or parent-turn misses:** inspect their `transcript.jsonl` selectively (focus on errors, retries, timeouts, user corrections, and final outputs — read `transcript_full.jsonl` only for truncated lines you need).

3. **Triage facts vs guesses (anti-bloat filter)**
   - **Keep:** reproduced bugs, exact error strings, verified URLs/flags/commands, timing/environment traps, missing guardrails, and user catches.
   - **Drop:** speculative ideas, one-off site hiccups, restating obvious code behavior, or bloated checklists nobody reads.
   - **Where each fix goes:**
     - Bug, UX paper cut, or missing primitive → `scripts/` (with a quick targeted test!).
     - Reusable domain knowledge (verified URLs, platform quirks, selectors) → `references/<topic>.md` (keep `SKILL.md` lean and linked).
     - Core invariant, flag caveat, or regression gate → `SKILL.md` (present tense, current state only).

4. **Propose (or apply) the minimal diff and verify**
   - Present a short table (`Severity | Location | Finding | Minimal fix`) and note any sibling skills/scripts where the same bug generalizes.
   - Apply approved edits in one clean pass, re-run the skill's syntax check + targeted regression check (especially the exact failure that triggered the improvement), and report the proof.
   - Never mutate global instructions (`AGENTS.md` / `CLAUDE.md`) silently mid-task.
