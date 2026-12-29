---
description: Rules for SQL, dbt models, metrics, and analytics transforms
globs: ["**/*.sql", "models/**", "dbt_project.yml", "**/*.yml", "metrics/**"]
alwaysApply: false
---
# Data and dbt rules

## Sources
- Run `data-ingest-gate` before loading any new source: public or licensed, terms checked, no personal data, provenance recorded.
- Every load writes source URL, pulled-at time, row count, and a content hash or etag.
- Raw data is immutable. Fix it in staging models, never by editing the landed file.

## Modeling
- Declare the grain before writing SQL. One sentence: what one row represents, plus the key columns that implement it. Kimball's rule: the grain is a binding contract; facts and dimensions that are not true to the grain do not belong on the table.
- Layers follow dbt Labs' project structure: `staging` (rename, cast, 1:1 with source, `source()` only here) -> `intermediate` (joins, re-grains, isolated logic) -> `marts` (business grain, what reports and metrics read). The word `staging` in this repo means that dbt layer only.
- Every model states its grain in the description. One-column grain: `unique` + `not_null`. Composite grain: a combination uniqueness test plus `not_null` on each key column.
- `relationships` applies to foreign keys that must resolve. `accepted_values` applies to columns with a closed domain. Neither is required on every model.
- The model's final output lists columns explicitly. A trailing `select * from final` is fine when the `final` CTE already names every column. Do not pass `select *` through joins or into a published model.
- Incremental models need a documented full-refresh path and a test that catches duplicates after a re-run of the same window.
- Pin the warehouse engine, adapter, and client versions; a client major bump is its own PR with the warehouse compatibility checked.
- Period-over-period and year-over-year comparisons use an entity-by-period spine joined to the facts, not a bare `lag()`. `lag()` compares with the previous row, so a missing period silently compares against the wrong one. With a spine, a missing period stays null and is visible.
- Slowly changing attributes are modeled on purpose (current-only vs history). Do not mix current and historical values in one column without a documented rule.

## Metrics
- A metric has one locked definition: name, grain, filters, time grain, unit, owner, and the SQL or semantic-layer expression. Run `metric-definition-gate` before a metric is used in a report.
- Two reports that claim the same metric name must compute it from the same definition.

## Verification
- `dbt build` (or the project's equivalent) green on the intended target, not only on a local dev target.
- Smoke checks after build: row counts within an expected band, max date fresh, no unexpected nulls in keys.
- Run `pipeline-ship` before calling a refresh green. The reviewer runs `data-quality-verify` on the snapshot.
- Cross-warehouse portability, when models target more than one warehouse, gets a three-layer offline check before it relies on a real warehouse:
  1. `dbt compile` (or `dbt parse`) once per target adapter, so adapter-dispatched macros resolve for each dialect.
  2. Static dialect checks: parse or transpile the compiled SQL per dialect with SQLGlot, and lint it with SQLFluff using each dialect.
  3. Free local stand-ins that actually execute the SQL where one exists, for example `fakesnow` in-process with dbt-snowflake.
- Static checks have limits. They can miss macro behavior that differs by adapter at run time, runtime semantics (type coercion, null ordering, division, time zones, identifier case), and warehouse-specific functions that parse but behave differently. A green static check is not a green warehouse run; say which layers ran and which targets remain unverified.

## Schema and lineage
- A breaking change (drop, rename, type narrow, grain change) runs `schema-contract-gate` first: list downstream models, metrics, and reports; choose expand-contract or a versioned replacement.
- Published models that other teams or reports depend on declare a contract (column names and types) where the tool supports it.

## Operations
- No new schedules or cron refreshes without approval (`guardrails/approval-gates.md`). On-demand first.
- Credentials come from environment variables or a secret store. Never print connection strings.
- Cost: dev runs use sampled or limited data; document any full scan that costs money.
- Publishing swaps atomically: build into a publish-candidate schema, run the tests there, then swap those objects onto the published names in one step. In CI, the swap step is gated on `if: success()`, so a failed build or test leaves the previous published tables in place.

## Reporting
- Reports read only from marts. Run `report-publish-bar` before anything goes on a public URL.
- Counts, totals, and freshness or snapshot dates shown in report prose come from marts or run-audit tables at build time, never typed into the text, so the words cannot drift from the charts.
- Describe anomalies as questions to investigate, never as accusations about a named party.
