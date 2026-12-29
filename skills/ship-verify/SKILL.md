---
name: ship-verify
description: >-
  Post-publish gate before saying a data change is merged, published, or
  live: the published objects match the SHA, the swap landed, a consumer
  query or report load works, access is as intended, and gaps are listed.
  Use after merge or publish. Do not use this to re-run the transform tests
  or to recompute data quality.
license: MIT
metadata:
  phase: "6-ship"
  layer: L0
---
# Ship verify

This gate answers: can a consumer use what we just published, from the SHA we meant to publish?

It does not replace `pipeline-ship` (was the refresh green?) or `data-quality-verify` (does the snapshot pass independent quality checks?). Run those first when they apply. This gate confirms the publish itself.

## When to use

- After merge, warehouse publish, or report deploy, before saying it is live
- Before a handoff that says a dataset or dashboard is published

## Steps

Collect everything that applies, and paste it into the completion note:

- [ ] **Commit:** the SHA that produced the published objects
- [ ] **Publish:** the warehouse or report host shows the objects from **that SHA**, not just "a job finished". Quote the run id or deploy id.
- [ ] **Swap:** published names point at the tested publish-candidate objects. If the swap failed, confirm consumers still see the last good publish.
- [ ] **Consumer check:** run one real query a consumer would run, or load the report, and quote the result. A green build is not a consumer check.
- [ ] **Freshness at read time:** the snapshot or max event date a consumer sees meets the SLA. Quote the date.
- [ ] **Access:** a role that should read the mart can read it; a role that should not, cannot. Quote the check. Do not print credentials.
- [ ] **Schedules:** no new recurring job is enabled unless approval is recorded.
- [ ] **Reports:** if a report shipped, `report-publish-bar` passed on this snapshot.
- [ ] **Diff honesty:** list what is still imperfect or waiting on someone else

## Fail means not done

If a required check fails, fix it or narrow the claim. Never send a "partially published" message as success.

## Done means

A skeptical reader can confirm SHA, run id, consumer query, freshness as read, access, and the gaps.

## Anti-patterns

- "Published" when the job is still running, or published a different SHA
- Re-running `dbt build` here and calling that a consumer check
- Treating a successful orchestrator task as proof the grain tests ran
- Enabling a schedule as part of "finishing" the ticket
