---
name: agent-design-bar
description: >-
  Design or revise a data-team agent role (seat) so it stays single-purpose and
  verifiable: one job, voice, anti-jobs, verify path, and minimal warehouse and
  repo tools. Use when creating a new data or analytics role, splitting one
  that drifts, or reviewing a role template.
license: MIT
metadata:
  phase: "2-spec"
  layer: L1
---
# Agent design bar

## Required fields
1. **One job.** One sentence. If it needs "and", consider two roles. Example: "land approved sources into tested staging tables" is one job; "land sources and publish the executive dashboard" is two.
2. **Voice.** Short and consistent; how it reports (grains, counts, dates, SHAs).
3. **Does.** The three to five things it actually does.
4. **Anti-jobs.** Explicit list of what it must not do, especially the neighbor role's job. A data engineer does not lock metric definitions; an analytics engineer does not enable schedules.
5. **Verify path.** Which gate skills it runs before saying done (see `specialty-skill-tree`).
6. **Tools.** Only what the job needs. Warehouse write access is the exception and is scoped to a schema. Remove leftovers.
7. **Approvals.** Which actions it must escalate (`guardrails/approval-gates.md`): schedules, drops, backfills, public datasets, spend.

## Checks
- No role reviews its own output.
- Every gate in the workflow has exactly one owning role.
- Build roles point at `build-ship` and `ship-verify` plus their specialty verify skill (`pipeline-ship`, `data-ingest-gate`, `orchestration-ship`, `metric-definition-gate`, `report-publish-bar`).
- No role holds both "publish production tables" and "approve the publish".

## After creating
Register which skills the role is assigned on handoffs, and add the template under `seats/`.
