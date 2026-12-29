# Verify

**Owner:** reviewer (not the builder). **Gate:** the specialty verify skill plus `code-review-checklist`.

| Work type | Verify skill |
|---|---|
| Data pipeline or model change | `pipeline-ship`, then `data-quality-verify` |
| New data source | `data-ingest-gate` |
| Schema or contract change | `schema-contract-gate` |
| Metric definition | `metric-definition-gate` |
| Orchestration or schedule | `orchestration-ship` |
| Report or dashboard | `report-publish-bar` |
| Published skills | `agent-skill-spec-check` |
| Upstream open-source contribution | `upstream-oss-contribution` |

1. Check out the exact SHA under review.
2. Re-run the checks yourself on the intended target. Do not trust the builder's output.
3. Walk each acceptance check and mark pass/fail with evidence (quoted counts, dates, test names).
4. Fail goes back to build with the failing check quoted. Two fails of the same class trigger a retro.
