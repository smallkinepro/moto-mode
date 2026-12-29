---
name: build-ship
description: >-
  Builder checklist for a data or analytics change before review: scoped diff,
  pipeline or dbt build green on a named target, grain tests that fail without
  the change, smoke counts and freshness, a secret scan, and an honest
  completion note. Use for any ingest, model, metric, orchestration, or report
  change before opening or updating a PR.
license: MIT
metadata:
  phase: "4-build"
  layer: L0
---
# Build ship

## When to use

Every ingest, model, metric, orchestration, or report change, before it goes to review.

## Steps

- [ ] Read the ticket, its spec (grain, sources, metrics, SLA), and the relevant rules before editing
- [ ] Reproduce the bug or confirm the current behavior with a query or a failing test
- [ ] Make the **smallest change** that meets the acceptance checks, with no drive-by refactors
- [ ] Add or update tests, and confirm at least once that they **fail without the change** (drop the uniqueness test or revert the grain fix, watch it fail, restore)
- [ ] Run the project's build and test commands on a **named target** (dev schema, CI schema, or warehouse). Record the exact commands and results. A compile is not a build.
- [ ] **Smoke:** quote row counts and the max event or snapshot date for every published model the change touches. Compare with the previous run.
- [ ] **Grain:** every published model the change touches still has uniqueness and not-null tests on its declared grain, and those tests ran
- [ ] For incremental models: re-run the same window and confirm no duplicates; confirm a full-refresh path still exists
- [ ] For schema changes: `schema-contract-gate` ran, and downstream models still build
- [ ] For a new source: `data-ingest-gate` passed and provenance was written
- [ ] **Secret scan:** no credentials, connection strings, tokens, or personal data in the diff, logs, fixtures, or compiled SQL artifacts
- [ ] **Scope check:** the diff contains only ticket scope, and follow-ups are filed as new tickets
- [ ] Write the completion note (below)

## Completion note

```markdown
**Ticket:** <link>
**Change:** <one paragraph>
**Target:** <dev / CI / warehouse name>
**Evidence:** <commands and results, test names, row counts, max dates>
**Acceptance checks:** <each ticked with evidence>
**Not done / known gaps:** <honest list, or "none">
**Follow-ups filed:** <links>
```

## Done means

A reviewer can confirm every claim from the note without rerunning anything, except the independent re-run that review requires. Publishing also requires [`ship-verify`](../ship-verify/SKILL.md) and [`pipeline-ship`](../pipeline-ship/SKILL.md).

## Anti-patterns

- Marking done after a local sample when the ticket targets the warehouse
- Calling a model "fixed" when grain tests were skipped
- Changing production schemas, grants, or schedules without an explicit ask
- Quoting "dbt build succeeded" without the target, the SHA, and the test count
