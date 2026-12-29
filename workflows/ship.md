# Ship

**Owner:** data engineer or analytics engineer, with human approval where the guardrails require it. **Gate:** `ship-verify`.

1. Confirm CI is green on the exact SHA being merged or published.
2. Merge, publish tables, deploy a report, or enable a schedule only with the approvals in `guardrails/approval-gates.md` (anything public, paid, scheduled, or irreversible).
3. Run `ship-verify`: published objects exist for that SHA, smoke checks on row counts and freshness, one real consumer check (query the mart, open the report).
4. Report: SHA, target, links to CI and the published objects, gate result, known gaps.

"Published" means a consumer can query the mart or open the report right now and see numbers from the snapshot you named.
