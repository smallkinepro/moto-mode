---
name: code-review-checklist
description: >-
  Independent review of a data pull request against its spec: re-run checks
  on the exact SHA and named target, walk acceptance checks with evidence,
  and inspect grain, joins, tests, cost, security, scope, and docs. Use when
  reviewing any ingest, model, metric, orchestration, or report change
  written by someone else. Pair with data-quality-verify for the snapshot
  itself.
license: MIT
metadata:
  phase: "5-verify"
  layer: L0
---
# Code review checklist

You did not write this change. Do not fix it; report.

This reviews the diff and the author's evidence. Quality of the snapshot is `data-quality-verify`. Whether the refresh is green is `pipeline-ship`. Whether consumers can read the publish is `ship-verify`.

## Setup
1. Check out the exact head SHA. Confirm CI is green on that SHA.
2. Re-run the pipeline or dbt build and tests on a named target. Quote the result, including test counts.

## Spec
3. Walk each acceptance check: pass or fail with evidence (counts, dates, metric values).
4. Flag anything in the diff the spec didn't ask for. A grain or metric change that was not in the locked spec is a fail.

## Correctness
5. Grain: declared, tested, and true after every join. Composite keys are tested as a combination. Look for fanout (one-to-many joins that duplicate facts).
6. Edge cases: empty source, late data, duplicate keys, null keys, time zones, daylight-saving boundaries, incremental re-runs.
7. Period comparisons use a spine, not a bare `lag()`, where missing periods are possible.
8. Errors and schema drift fail closed or quarantine; they are not swallowed.
9. Tests: a bug-fix regression test fails on the unfixed revision; a new test was shown to catch a bad row. Quote the author's evidence, then re-run the tests yourself.

## Security, cost, and safety
10. No secrets, no personal data in fixtures, no new unvetted dependencies, no injection paths in generated SQL.
11. Dev runs are sampled or limited. A full scan on a metered warehouse is justified in the PR.
12. Destructive operations follow `guardrails/destructive-ops.md`. Schedules follow `guardrails/approval-gates.md`.

## Maintainability
13. The model's final output lists columns explicitly. A trailing `select * from final` is fine when `final` already names every column. No dead code or stray debug output.
14. YAML descriptions, metric definitions, and docs updated in the same PR.

## Verdict
Approve, or request changes with each failing item quoted with file and line. A second failure of the same class goes to retro (`workflows/retro.md`).
