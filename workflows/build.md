# Build

**Owner:** data engineer or analytics engineer, as assigned. **Gate:** `build-ship`.

1. Branch from the latest main. Confirm the baseline build and tests are green on the dev or CI target.
2. If the change loads a new source, run `data-ingest-gate` before the first load.
3. If the change drops, renames, or retypes a published column, or changes grain, run `schema-contract-gate` before editing consumers.
4. Implement the smallest change that meets the acceptance checks.
5. Add tests for the changed behavior. For a bug fix, keep a regression test that fails on the unfixed revision. For a new test, show that it catches a bad row.
6. Run the pipeline build, tests, and the secret scan locally on a sampled or disposable target.
7. Run `build-ship`. Open the PR with what, why, how verified (commands, row counts, max dates), risks.
8. Hand off to the reviewer with the SHA, the target, and the gate output.

Scope creep goes into follow-up tickets, not this PR.
