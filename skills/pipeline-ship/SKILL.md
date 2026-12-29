---
name: pipeline-ship
description: >-
  Gate before a transform build or refresh is called green: full build and
  tests on the intended target, grain tests that match each model's key,
  source freshness, row-count and max-date smoke checks, and atomic publish
  from a publish-candidate schema. Use after models change or before anyone
  says the pipeline is green. Not the author's pre-PR note and not the
  post-publish consumer check.
license: MIT
metadata:
  phase: "4-build"
  layer: L1
---
# Pipeline ship

This gate answers one question: did the transform build succeed on the intended target, with the tests and smoke checks that make "green" mean something?

It is not `build-ship` (author, before review), not `data-quality-verify` (reviewer recomputes quality on the snapshot), and not `ship-verify` (after publish, consumers can read it).

## When to use

- Transformation models changed (SQL models, dataframes, dbt-style projects)
- Before a manual or scheduled refresh is reported as green

## Steps

- [ ] Install dependencies, then run the full build (models and tests) against the **intended target** (CI schema for CI, the warehouse target the refresh uses for production)
- [ ] Sources are declared, with freshness expectations where it matters
- [ ] **Grain tests match the declared key.** One-column grain: `unique` and `not_null` on that column. Composite grain: a combination uniqueness test (for example `dbt_utils.unique_combination_of_columns`, or a singular test that groups by the key columns) plus `not_null` on each key column. `unique` on one column of a composite key is not a grain test.
- [ ] **Other tests where they apply:** `relationships` on foreign keys that must resolve; `accepted_values` on columns with a closed domain; a custom test for a business rule the spec names. Do not add all four built-in tests to every model.
- [ ] **Smoke:** query row counts and the max snapshot or event date for the models this build wrote, and record them in a run audit
- [ ] Compare counts with the previous run, and flag swings over the ticket's threshold
- [ ] Incremental models: re-run the same window; the grain test still passes
- [ ] A full rebuild finishes on the target, not only an incremental run
- [ ] **Portability:** if the models target more than one warehouse, run the three-layer offline check: `dbt compile` per target adapter, SQLGlot/SQLFluff dialect checks per dialect, and a free local stand-in that executes the SQL where one exists (for example `fakesnow`). Record which layers ran. Static checks do not prove runtime semantics, adapter macro behavior, or warehouse-specific functions, so name any target not executed.
- [ ] **Atomic publish:** build into a publish-candidate schema, run the tests there, then swap those objects onto the published names in one step. In CI the swap runs only on `if: success()`, so a failure keeps the last good publish. The dbt `staging` layer is unrelated: it is the 1:1 source cleanup layer.
- [ ] **Period comparisons:** year-over-year or period-over-period columns are computed from an entity-by-period spine, not a bare `lag()`, so missing periods do not shift the comparison
- [ ] No secrets in stdout, artifacts, or committed profiles
- [ ] **Schedules:** do not add or claim a recurring schedule unless the owner approved it

## Fail closed

A red build, a missing grain test, a missing smoke check, a failed swap, or an unapproved schedule means the refresh is not green.

## Done means

Build and tests are green on the intended target, the smoke numbers are recorded, and the published names still point at the last good publish if the swap did not run.

## Anti-patterns

- Reporting "pipeline green" from a partial or incremental run
- Treating `unique` on `order_id` as proof of a grain that is `(order_id, line_number)`
- Publishing by dropping and rebuilding the live tables in place
- Calling this gate instead of `data-quality-verify` when the question is whether a reviewer independently trusts the snapshot
