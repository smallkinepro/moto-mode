---
name: schema-contract-gate
description: >-
  Gate for a schema or contract change on a published model: classify additive
  versus breaking, list downstream models, metrics, and reports, choose
  expand-contract or a versioned replacement, and prove consumers still build.
  Use before dropping, renaming, retyping, or re-graining a published column
  or table.
license: MIT
metadata:
  phase: "3-build"
  layer: L1
---
# Schema contract gate

A published column is a contract with every consumer that reads it. Change the contract on purpose.

## When to use

- Dropping, renaming, or narrowing the type of a published column
- Changing the grain of a published model
- Adding a column that changes uniqueness or nullability of the grain
- Tightening or relaxing a declared model contract

## Classify

| Change | Class | Default path |
|---|---|---|
| Add a nullable column | Additive | Ship with docs; consumers ignore it |
| Add a not-null column | Breaking for writers | Backfill, then constrain |
| Rename or drop a column | Breaking | Expand-contract |
| Narrow a type (for example timestamp to date) | Breaking | Expand-contract |
| Change grain | Breaking | New model version; do not mutate in place |

## Steps

- [ ] **Name the object and the change** exactly: model, column, old type, new type, old grain, new grain.
- [ ] **List consumers.** Downstream models (`ref` / lineage), metrics, reports, extracts, and reverse-ETL jobs. If lineage is incomplete, query the warehouse catalog and search the repo; say what you could not see.
- [ ] **Choose the path.**
  - Expand-contract: add the new column or model, dual-write or backfill, migrate consumers, then remove the old one in a later PR.
  - Versioned replacement: publish `model_v2` at the new grain, leave `model_v1` until consumers move.
- [ ] **Compatibility window.** Write how long the old contract stays, and who owns migrating each consumer.
- [ ] **Tests.** Grain tests and contracts updated, including combination uniqueness when the grain is composite. A consumer build on the same SHA still succeeds, or the failing consumers are listed as follow-up tickets with owners.
- [ ] **Docs.** YAML descriptions and metric definitions updated in the same PR as the expand step.
- [ ] **Approval.** Dropping the old column or table on a published target follows `guardrails/destructive-ops.md` and `guardrails/approval-gates.md`.

## Done means

The change is classified, consumers are listed, the migration path is written, tests cover the new contract, and no published consumer is left reading a removed column without a ticket.

## Anti-patterns

- Renaming a column in place because "nothing should be using the old name"
- Changing grain and keeping the same model name
- Treating a successful build of the changed model as proof that reports still work
