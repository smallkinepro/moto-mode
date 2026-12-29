---
name: data-quality-verify
description: >-
  Independent recompute of a snapshot's data quality: composite or single
  grain, completeness, referential consistency, currentness, volume, and one
  metric spot check, with failing keys quoted. Use when reviewing a pipeline
  or model change, or when a consumer reports a wrong or stale number. Do not
  use this as the author's build checklist.
license: MIT
metadata:
  phase: "5-verify"
  layer: L1
---
# Data quality verify

You did not build this snapshot. Query it yourself. ISO/IEC 25012 names the inherent characteristics this gate uses: accuracy, completeness, consistency, credibility, and currentness.

This is the reviewer's quality pass. `pipeline-ship` is the builder's "refresh is green" gate. `code-review-checklist` covers the diff, spec, and safety. `ship-verify` confirms consumers can read what was published.

## When to use

- Reviewing a pipeline or model change after the author ran `pipeline-ship`
- A consumer reports a wrong total, a duplicate, or stale data
- Before a report is published, as the independent pass on that snapshot

## Steps

Record the SHA, the target, the snapshot or run id, and the queries you ran.

1. **Grain (consistency).** Use the declared key columns, including every column of a composite key.
   - Duplicate check: `SELECT <key columns>, COUNT(*) FROM <model> GROUP BY <key columns> HAVING COUNT(*) > 1`. Any row fails.
   - Null check: count rows where any key column is null. Any such row fails.
   - Do not use `COUNT(DISTINCT single_column)` as a composite-grain check, and do not treat `COUNT(*) = COUNT(DISTINCT key)` as sufficient when the key has more than one column.
2. **Completeness.** Required columns have the expected null rate. Compare with the spec. A sudden jump in nulls fails even if a `not_null` test was never added.
3. **Referential consistency.** Where the spec declares a foreign key, child keys exist in the parent. Quote the orphan count. Skip this check when the model has no declared foreign key.
4. **Accepted values.** Where the spec declares a closed domain, quote any unexpected values. Skip this check when the domain is open.
5. **Currentness.** Max event or snapshot date meets the SLA. Quote the date and the run start.
6. **Volume.** Row counts versus the previous successful run, against the ticket's band. Quote both counts and the percent change.
7. **Accuracy spot check.** If the change touches a locked metric, recompute at least one headline number from that definition and compare with the mart. Quote both numbers.
8. **Sample failures.** If any check fails, quote a handful of failing keys. Do not paste personal data.
9. **Credibility.** If a number moved sharply, say whether the source extract moved with it or only the transform did.

## Fail closed

A duplicate grain, a missed SLA, a metric mismatch, or a volume swing outside the band with no documented cause is a fail. Send it back with the query and the quoted result.

## Done means

Every applicable check is pass or fail with quoted evidence, and the reviewer did not rely on the builder's smoke output.

## Anti-patterns

- Re-reading the builder's test log instead of querying the tables
- Passing currentness because the job succeeded
- Checking uniqueness of one column when the grain is composite
- Sampling only the first partition
