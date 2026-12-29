---
name: ticket-acceptance-criteria
description: >-
  Make a data or analytics ticket buildable without follow-up questions: scope
  in and out, grain, observable acceptance checks, dependencies with owners,
  sequence, and the gate skill each role will run. Use when writing or
  grooming a ticket before spec lock or build starts.
license: MIT
metadata:
  phase: "1-intake"
  layer: L1
---
# Ticket acceptance criteria

## A ready ticket has
1. **Goal** in one sentence, in consumer terms (who uses the data and for what).
2. **Scope.** In and out, explicitly. Out-of-scope ideas become separate tickets.
3. **Grain and sources.** The published grain, and which sources are in play. If either is unknown, the ticket is not ready; send it through spec lock.
4. **Acceptance checks.** Observable and binary. Bad: "the pipeline is reliable". Good: "`fct_orders` has unique `order_id`, row count within ±5% of the previous run, and `max(ordered_at)` is within 24 hours of the run start on the CI target".
5. **Dependencies.** Source access, warehouse role, locked metric definition, each with an owner.
6. **Sequence.** What this unblocks, and any due date.
7. **Gates.** Which skill each role runs (for example `data-ingest-gate`, `pipeline-ship`, `report-publish-bar`, `ship-verify`).
8. **Links** to the locked spec, metric definitions, and any SLA locks.

## Before marking Ready
- Every acceptance check can be verified by someone other than the builder, with a query or a test.
- Money, schedule, public-dataset, or grain changes go to a human, not into the ticket silently.
