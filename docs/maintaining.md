# Maintaining this repo

This file is for people who change moto-mode itself. It is not an installable skill.

## Skills

Each skill is `skills/<slug>/SKILL.md`. Required frontmatter: `name` equal to the folder slug, `description` that says what the skill does and when to use it, and `license: MIT`.

Validate with the Agent Skills reference checker, pinned to the same commit CI uses:

```bash
pip install "git+https://github.com/agentskills/agentskills.git@69ef37e9424c0a7ea9dd2293b559e43ec8176379#subdirectory=skills-ref"
python3 scripts/validate.py
for d in skills/*/; do skills-ref validate "$d"; done
```

`scripts/validate.py` also checks that `name` matches the folder, that `license: MIT` is present, and that removed paths have not come back.

After adding or removing a skill, update `.claude-plugin/marketplace.json` so the Claude smoke test still lists every skill folder.

## Rules

Edit `rules/*.md`, then run `python3 scripts/render_rules.py`. CI runs `python3 scripts/render_rules.py --check` and fails if `.cursor/rules/*.mdc` or `CLAUDE.md` is stale.

## After a failed gate or a correction

1. Name the failure as a mechanism, not a symptom. Example: "order revenue doubled because the grain was `order_id` and the join to order items was one-to-many".
2. Edit the skill or rule that should have caught it. Prefer a checklist bullet on an existing skill over a new skill.
3. Keep the edit generic. Project names, people, warehouse ids, and table names stay in the handoff.
4. Re-run the skill validation commands above.
5. The next similar handoff names the updated skill or rule.

## Which installable skill to run

| Moment | Skill |
|---|---|
| Spec still has open grain, source, metric, or SLA decisions | `grill-me`, then `spec-lock-pass` |
| New source about to land | `data-ingest-gate` |
| Author finishing a change, before the PR | `build-ship` |
| Transform build about to be called green | `pipeline-ship` |
| DAG, schedule, or backfill | `orchestration-ship` |
| Published column or grain changing | `schema-contract-gate` |
| Metric about to be used in a report | `metric-definition-gate` |
| Independent review of a change | `code-review-checklist` plus the specialty gate |
| Independent recompute of a snapshot's quality | `data-quality-verify` |
| Report or dashboard about to be shared | `report-publish-bar` |
| After merge or publish, before saying it is live | `ship-verify` |
