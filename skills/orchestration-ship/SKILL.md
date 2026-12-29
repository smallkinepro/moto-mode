---
name: orchestration-ship
description: >-
  Ship checklist for a DAG, job, or scheduled pipeline: idempotent tasks,
  retries with a cap, timeouts, freshness sensors, safe backfill, no
  unapproved schedule, and a named owner. Use when adding or changing
  orchestration, or before a job is called ready to run unattended.
license: MIT
metadata:
  phase: "4-build"
  layer: L1
---
# Orchestration ship

## When to use

- A DAG, workflow, or job definition changed
- A pipeline is about to run on a schedule
- A backfill or catchup is proposed

## Steps

- [ ] **Idempotent tasks.** Re-running the same window replaces or upserts; it does not append duplicates. Quote the test or the re-run counts.
- [ ] **Windowing.** Each run has an explicit data interval. Late data uses a documented lookback, not "whatever arrived".
- [ ] **Retries.** Transient failures retry with a cap and backoff. Permanent failures (schema drift, auth) fail the run.
- [ ] **Timeouts.** Every task has a timeout shorter than the job default.
- [ ] **Freshness.** A late source past the SLA fails or alerts; downstream does not publish stale marts as if they were current.
- [ ] **Dependencies.** Downstream tasks wait on tested publishes, not only on "extract finished".
- [ ] **Secrets.** Connections come from the orchestrator's secret store. Logs are redacted.
- [ ] **Observability.** Run id, row counts, and max dates land in a run audit a reviewer can query.
- [ ] **Schedule.** Default is off. Enabling cron, catchup, or a recurring trigger needs recorded human approval (`guardrails/approval-gates.md`).
- [ ] **Backfill.** A production backfill has a written window, cost estimate, concurrency limit, and rollback. It needs approval. Catchup on first enable is a backfill.
- [ ] **Owner.** The job names an owning role and a failure contact path that is not a personal email in the public repo.
- [ ] Run [`pipeline-ship`](../pipeline-ship/SKILL.md) on the models the job publishes.

## Fail closed

An unapproved schedule, a non-idempotent load, a missing timeout, or a backfill without a window means the job is not ready.

## Done means

A reviewer can re-run one window, see the same published grain, and confirm the schedule state matches the approval record.

## Anti-patterns

- Enabling catchup to "fill history" without treating it as a backfill
- Retrying a schema-drift failure until the timeout
- Publishing marts from a sensor that skipped because the source was late
