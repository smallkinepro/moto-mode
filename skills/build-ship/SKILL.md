---
name: build-ship
description: >-
  Author checklist before a data or analytics change goes to review: scoped
  diff, build and tests on a named dev or CI target, tests that catch the
  intended failure, and a completion note. Use when opening or updating a PR.
  Do not use this to call a refresh green or a publish live.
license: MIT
metadata:
  phase: "4-build"
  layer: L0
---
# Build ship

This is the author's pre-review gate. It does not call a refresh green (`pipeline-ship`) and it does not confirm a publish (`ship-verify`).

## When to use

Every ingest, model, metric, orchestration, or report change, before it goes to review.

## Steps

- [ ] Read the ticket, its spec (grain, sources, metrics, SLA), and the relevant rules before editing
- [ ] Reproduce the bug or confirm the current behavior with a query or a failing test
- [ ] Make the **smallest change** that meets the acceptance checks, with no drive-by refactors
- [ ] Add or update tests for the behavior that changed. Then prove each new or changed test can fail:
  - **Bug fix:** keep a regression test that fails on the unfixed code or data, then passes after the fix. Quote both runs.
  - **New or tightened test:** show that it catches a bad row. Use a unit-test fixture, or insert the bad row into a clone in a scratch schema, run the test, quote the failure, then drop the clone. Do not insert bad rows into a published table.
- [ ] Run the project's build and test commands on a **named target** (dev schema or CI schema). Record the exact commands and results. A compile is not a build.
- [ ] **Grain tests exist** for every published model the change touches: `unique` + `not_null` when the grain is one column; a combination uniqueness test plus `not_null` on each key column when the grain is composite
- [ ] For a new source: `data-ingest-gate` passed and provenance was written
- [ ] For a schema or grain change: `schema-contract-gate` ran
- [ ] **Secret scan:** no credentials, connection strings, tokens, or personal data in the diff, logs, fixtures, or compiled SQL artifacts
- [ ] **Scope check:** the diff contains only ticket scope, and follow-ups are filed as new tickets
- [ ] Write the completion note (below)

## Completion note

```markdown
**Ticket:** <link>
**Change:** <one paragraph>
**Target:** <dev or CI schema>
**Evidence:** <commands and results, test names, and how each new test was shown to fail>
**Acceptance checks:** <each ticked with evidence>
**Not done / known gaps:** <honest list, or "none">
**Follow-ups filed:** <links>
```

## Done means

A reviewer can see what changed, which target ran, and that the new tests can fail. Calling the refresh green is `pipeline-ship`. Independent quality recompute is `data-quality-verify`. Confirming consumers can read the publish is `ship-verify`.

## Anti-patterns

- Using this checklist to declare a production refresh green
- Adding a uniqueness test and never showing that a duplicate would fail it
- Quoting "dbt build succeeded" without the target, the SHA, and the test count
