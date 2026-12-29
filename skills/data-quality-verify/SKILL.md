---
name: data-quality-verify
description: >-
  Independent data-quality verification of a published snapshot: recompute
  grain, completeness, consistency, and currentness checks, compare row-count
  bands and max dates, and sample failing rows. Use when reviewing a pipeline
  or model change, or when a consumer reports a wrong or stale number.
license: MIT
metadata:
  phase: "5-verify"
  layer: L1
---
# Data quality verify

You did not build this snapshot. Recompute the checks. ISO/IEC 25012 names the inherent characteristics this gate cares about most: accuracy, completeness, consistency, credibility, and currentness.

## When to use

- Reviewing a pipeline or model change after `pipeline-ship`
- A consumer reports a wrong total, a duplicate, or stale data
- Before a report is published, as the independent pass

## Steps

Record the SHA, the target, the snapshot or run id, and the queries you ran.

1. **Grain (consistency).** For each published model in scope, `SELECT` the declared key, count rows, count distinct keys, count null keys. Any duplicate or null fails.
2. **Completeness.** Required columns have the expected null rate. Compare with the spec. A sudden jump in nulls fails even if a `not_null` test was never added.
3. **Referential consistency.** Child keys exist in the parent dimension. Quote the orphan count.
4. **Accepted values.** Closed domains contain only allowed values. Quote unexpected values.
5. **Currentness.** Max event or snapshot date meets the SLA. Quote the date and the run start.
6. **Volume.** Row counts versus the previous successful run, against the ticket's band. Quote both counts and the percent change.
7. **Accuracy spot check.** Recompute at least one headline metric from the locked definition (`metric-definition-gate`) and compare with the mart. Quote both numbers.
8. **Sample failures.** If any check fails, quote a handful of failing keys. Do not paste personal data.
9. **Credibility.** If a number moved sharply, say whether the source extract moved with it or only the transform did.

## Fail closed

A duplicate grain, a missed SLA, a metric mismatch, or a volume swing outside the band with no documented cause is a fail. Send it back with the query and the quoted result.

## Done means

Every check above is pass or fail with quoted evidence, and the reviewer did not rely on the builder's smoke output.

## Anti-patterns

- Re-reading the builder's test log instead of querying the published tables
- Passing currentness because the job succeeded
- Sampling only the first partition
