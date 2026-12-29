---
name: spec-lock-pass
description: >-
  Clarity gate for a data or analytics spec before build spends a cycle on it.
  Checks declared grain and key columns, sources, metric definitions,
  freshness SLA, testable requirements, non-goals, locked versus open
  decisions, prior art, and failure states. Use before asking for spec
  approval or handing a spec to build.
license: MIT
metadata:
  phase: "1-discovery-and-spec"
  layer: L1
---
# Spec lock pass

## When to use

- A spec draft is ready for owner approval
- Build keeps asking "what is the grain?" or "which metric definition?"
- A spec changed after it was locked

## Steps

- [ ] **Core outcome:** one sentence on who consumes the data and which decision it supports
- [ ] **Sources:** each source named, with license or access path, and whether `data-ingest-gate` has passed
- [ ] **Prior art:** existing connectors, dbt packages, and metric definitions were checked. Do not rebuild what the project already has. A new dependency names license, maintenance, and why the current tools are not enough.
- [ ] **Grain:** every published model has a one-sentence grain declaration and the key columns that implement it, including composite keys
- [ ] **Metrics:** every metric in scope has a draft definition (name, grain, filters, time grain, unit) or is listed as out of scope
- [ ] **Freshness SLA:** how late the data may be, and what happens when the source misses it
- [ ] **Numbered requirements** (`R1`, `R2`, ...), each observable and testable (counts, tests, metric values)
- [ ] **Non-goals** listed explicitly
- [ ] **Locks versus open:** every decision is marked locked or open. Open items have an owner and the phase they must close by.
- [ ] **Failure and empty states:** late source, empty load, schema drift, failed tests, partial backfill
- [ ] **Numbers that change behavior** (lookback windows, count-swing thresholds, sample rates, retention) are named, given a value, and marked tunable or locked
- [ ] **Rules as logic:** grain, filters, and slowly-changing rules written as precise conditions, tables, or SQL sketches, not prose
- [ ] **Consumers:** reports, extracts, and downstream models that will read the published objects
- [ ] **Acceptance signals** that map to requirement IDs and that someone other than the builder can verify
- [ ] **Deviations section** for places where the current warehouse differs from the spec
- [ ] **Locks are written in the spec file.** A lock that exists only in chat doesn't count.

## Done means

Build can implement without re-asking grain, key columns, sources, metrics, or SLA, and the owner has approved a specific version (record the date and version in the spec).

## Anti-patterns

- Requirements that describe implementation instead of the published grain and checks
- A grain declared in prose with no key columns
- "TBD" without an owner
- Silent edits after the lock. Add a change note instead.
- A metric named in the spec with no definition
