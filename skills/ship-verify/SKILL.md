---
name: ship-verify
description: >-
  Evidence gate before saying a data change is done, published, merged, or
  live: build command, commit SHA, published objects for that SHA, smoke
  checks on row counts and freshness, a real consumer query or report load,
  and an honest list of gaps. Use before any publish, merge, deploy, or
  "it's live" handoff.
license: MIT
metadata:
  phase: "6-ship"
  layer: L0
---
# Ship verify

Don't claim done, announce "published", or ask anyone to "take a look" until this gate passes.

## When to use

- Before reporting any merge, warehouse publish, report deploy, or release as done
- Before a handoff that says a dataset or dashboard is live

## Steps

Collect everything that applies, and paste it into the completion note:

- [ ] **Build:** the build command exited 0 on the named target. Write down the command and the target.
- [ ] **Commit:** the SHA that produced the published objects
- [ ] **Publish:** the warehouse or report host shows the objects from **that SHA**, not just "a job finished". Quote the run id or deploy id.
- [ ] **Atomic swap:** published names point at the tested staging objects. The previous publish is still recoverable.
- [ ] **Smoke:** row counts and max dates for every published model the change touched, compared with the previous run. Include dimensions and marts, not only the first table.
- [ ] **Freshness:** the snapshot or max event date meets the SLA in the spec. A successful job that served yesterday's data is a fail.
- [ ] **Consumer check:** run one real query a consumer would run, or load the report, and quote the result. A green build is not a consumer check.
- [ ] **Access:** a role that should read the mart can read it; a role that should not, cannot. Quote the check. Do not print credentials.
- [ ] **Schedules:** no new recurring job is enabled unless approval is recorded.
- [ ] **Reports:** if a report shipped, `report-publish-bar` passed on this snapshot.
- [ ] **Diff honesty:** list what's still imperfect or waiting on someone else

## Fail means not done

If a required check fails, fix it or narrow the claim. Never send a "partially published" message as success. If the swap failed, confirm consumers still see the last good publish.

## Done means

A skeptical reader can confirm every claim from the note: SHA, target, run id, smoke results, consumer query, freshness, and the gaps.

## Anti-patterns

- "Published" when the job is still running, or published a different SHA
- Smoke-testing one staging model and calling the marts green
- Hiding known gaps to make the note look clean
- Treating a successful orchestrator task as proof the grain tests ran
- Enabling a schedule as part of "finishing" the ticket
