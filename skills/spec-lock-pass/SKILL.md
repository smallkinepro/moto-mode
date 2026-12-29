---
name: spec-lock-pass
description: >-
  Clarity gate for a data or analytics spec before build spends a cycle on it.
  Checks declared grain, sources, metric definitions, freshness SLA, testable
  requirements, non-goals, locked versus open decisions, and failure states.
  Use before asking for spec approval or handing a spec to build.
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
- [ ] **Grain:** every published model has a one-sentence grain declaration
- [ ] **Metrics:** every metric in scope has a draft definition (name, grain, filters, time grain, unit) or is listed as out of scope
- [ ] **Freshness SLA:** how late the data may be, and what happens when the source misses it
- [ ] **Numbered requirements** (`R1`, `R2`, ...), each observable and testable (counts, tests, metric values)
- [ ] **Non-goals** listed explicitly
- [ ] **Locks versus open:** every decision is marked locked or open. Open items have an owner and the phase they must close by.
- [ ] **Failure and empty states:** late source, empty load, schema drift, failed tests, partial backfill
- [ ] **Numbers that change behavior** (lookback windows, count-swing thresholds, sample rates, retention) are named, given a value, and marked tunable or locked
- [ ] **Rules as logic:** grain, filters, and slowly-changing rules written as precise conditions, tables, or SQL sketches, not prose
- [ ] **Consumers:** reports, extracts, and downstream models that will read the published objects
- [ ] **Anti-jobs:** what this change must not drag other roles into
- [ ] **Acceptance signals** that map to requirement IDs
- [ ] **Deviations section** for places where the current warehouse differs from the spec
- [ ] **Locks are written in the spec file.** A lock that exists only in chat doesn't count.

## Done means

Build can implement without re-asking grain, sources, metrics, or SLA, and the owner has approved a specific version (record the date and version in the spec).

## Anti-patterns

- Requirements that describe implementation instead of the published grain and checks
- "TBD" without an owner
- Silent edits after the lock. Add a change note instead.
- A metric named in the spec with no definition
