---
description: Rules for ingest, orchestration, warehouse operations, and pipeline code
globs: ["**/*.{py,yml,yaml,toml,json}", "dags/**", "pipelines/**", "orchestration/**", "airflow.cfg"]
alwaysApply: false
---
# Pipeline and orchestration rules

## Before writing
- Read the spec: source, grain, SLA, freshness, and acceptance checks. If they are not testable, stop and send it back through `spec-lock-pass`.
- Run the existing pipeline tests and a sampled build first so you know the baseline is green.
- Check for an existing connector, dbt package, or loader before writing one. A new dependency names license, maintenance, and the gap it fills.

## Ingest
- Prefer official APIs and bulk downloads over scraping. Record license or terms.
- Loads are idempotent: replaying the same snapshot does not duplicate rows. Use a natural key plus snapshot id, or replace-by-partition.
- Land files as received. Schema drift is detected (new columns, missing columns, type changes) and fails closed or quarantines; it does not silently drop fields.
- Late-arriving and duplicate events have a documented rule (watermark, dedupe key, lookback window).

## Orchestration
- A job is a pure function of its inputs and its run window. Retries must be safe.
- Catchup and backfill are explicit. A production backfill needs approval (`guardrails/approval-gates.md`) and a written window, cost estimate, and rollback.
- Every task has a timeout, a retry policy with a cap, and an owner. A hung extract must not burn the default job timeout.
- Sensors and freshness checks fail the run when the source is late past the SLA; they do not skip downstream silently.
- Run `orchestration-ship` before a DAG or scheduled job is called ready. Schedules stay off until a human approves them.

## Warehouse operations
- Dev and CI use a separate schema or database from published tables.
- Grants follow least privilege. Pipeline roles write the publish-candidate schema; they do not own production grants they do not need.
- `DROP`, `TRUNCATE`, overwrite-by-partition, and full refresh of a published incremental model follow `guardrails/destructive-ops.md`.
- Pin orchestrator, adapter, and client versions. Bump deliberately, in its own PR.

## Tests
- A bug fix gets a regression test that fails on the unfixed revision and passes after the fix.
- A new or tightened data test is shown to catch a bad row, using a fixture or a scratch clone, never a published table.
- Deterministic tests only: fixed clocks, fixed seeds, no live network in unit tests. Integration tests name the warehouse target they ran against.
- A required check that is flaky is a bug to fix, not a check to skip.

## CI
- CI is the source of truth; "works on my machine" is not a pass.
- CI builds against a disposable schema and drops it after, or uses a sampled warehouse. It never writes published production names.
- Every job and long step has a timeout.
- Cache by a single shared key saved by one job; record warm vs cold wall time.

## PRs
- One concern per PR. Title says the behavior change (new source, grain change, metric, backfill).
- Body: what, why, how verified (commands + row counts + dates), risks, follow-ups.
- Run `build-ship` before opening; a separate reviewer runs `code-review-checklist` and the specialty gate.
- Author and committer email are the host's noreply address, and no `Co-authored-by:` trailer carries a personal address. Check before pushing: `git log --format='%h %ae %ce' main..HEAD`.
- Merge with rebase-merge, not squash-merge, so the original noreply authorship is kept on the default branch.
