# Tuning, propagation, and audit reference

Detailed checklists for Modes 3–5 of `build-my-team`.

## Mode 3: Tune from feedback or real-world data

Use whenever the user spots a miss ("the reviewer should have caught this"), reinforces a win ("keep doing this"), or shares real-world metrics or A/B test results.

1. **Diagnose the root cause** before editing:
   - Missing gate or criterion?
   - Vague wording the agent rationalized past?
   - Sensory blind spot (lacked a way to inspect the real output)?
   - Contradiction with another rule or upstream step?
2. **Generalize the lesson**: encode the underlying principle, never a brittle rule tied to one single file, example, or date.
3. **Add a concrete check**: if the miss happened because the reviewer could not observe the flaw, add the exact command, artifact inspection step, or rubric needed to catch the whole class of failures next time.
4. **Preserve positive wins**: when the user praises a specific pattern, codify *why* it worked so future runs do not regress.
5. **Separate evidence from hypotheses**:
   - Promote real-world metrics and A/B test winners into default rules only when backed by observed outcomes.
   - Keep active experiments and untested hunches in a project experiment log rather than hardcoding them into prompts.
6. **Escalate trust**: once a review skill or project reviewer consistently catches the user's failure modes, auto-apply routine fixes and interrupt the user only for real blockers and final sign-off.

## Mode 4: Propagate across siblings

Whenever a rule, format, storage location, or quality bar changes on one skill or project agent:

1. List every sibling skill, private project agent in the same pipeline, and relevant `AGENTS.md`.
2. Update all affected siblings in one pass so upstream steps produce what downstream reviewers require and nothing retains retired instructions.
3. Keep each rule owned by the right layer (`AGENTS.md` for minimal always-on preferences/context; skills for workflows and dynamic review protocols; project agents only for private project pipelines).

## Mode 5: Periodic audit and prune

Run on request or after several rounds of edits on an active setup:

1. **Skill-first & redundancy check**: flag global or generic standalone `agent.md` files that should be converted into portable skills (spawning a read-only subagent when independent critique is needed), extract format rules or scripts trapped inside `.agents/agents/<role>/` into shared skills (`SKILL.md` + `scripts/`), and remove duplicate rules between `AGENTS.md` and skills.
2. **Human-first vs engineer-bias audit**: inspect reviewers for signs they grade technical telemetry, regex scores, or surface metrics while missing user comprehension, taste, visual affordance, or purpose. Reorder protocols so human-perspective evaluation is Gate 1.
3. **Contradiction and drift check**: compare sibling skills, project agents, and `AGENTS.md` for conflicting targets, outdated tool names, or stale paths.
4. **Prune bloat**: move bulky checklists out of `SKILL.md` into `references/`, merge duplicates, and delete narrow steering workarounds that only existed for older model limitations.
5. **Cost and ROI check**: flag skills or agents that are rarely useful, spawn unnecessary multi-agent overhead on simple work, or trigger avoidable external API spend.
