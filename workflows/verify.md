# Verify

**Owner:** reviewer (not the author). **Gate:** `code-review-checklist` plus the specialty gate.

| Work type | Specialty gate |
|---|---|
| Data pipeline or model change | `pipeline-ship` if the author has not already recorded it on this SHA, then `data-quality-verify` |
| New data source | `data-ingest-gate` |
| Schema or contract change | `schema-contract-gate` |
| Metric definition | `metric-definition-gate` |
| Orchestration or schedule | `orchestration-ship` |
| Report or dashboard | `report-publish-bar`, then `data-quality-verify` on the snapshot |

1. Check out the exact SHA under review.
2. Re-run the checks yourself on the intended target. Do not trust the author's output.
3. Walk each acceptance check and mark pass/fail with evidence (quoted counts, dates, test names).
4. Fail goes back to build with the failing check quoted. Two fails of the same class trigger a retro.
