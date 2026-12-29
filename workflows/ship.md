# Ship

**Owner:** data engineer or analytics engineer, with human approval where the guardrails require it. **Gate:** `ship-verify`.

1. Confirm CI is green on the exact SHA being merged or published.
2. Confirm `pipeline-ship` passed on that SHA when models or a refresh are in scope.
3. Merge, publish tables, deploy a report, or enable a schedule only with the approvals in `guardrails/approval-gates.md` (anything public, paid, scheduled, or irreversible).
4. Run `ship-verify`: published objects exist for that SHA, the swap landed, one real consumer query or report load, access as intended.
5. Report: SHA, target, links to CI and the published objects, gate result, known gaps.

"Published" means a consumer can query the mart or open the report right now and see numbers from the snapshot you named.
