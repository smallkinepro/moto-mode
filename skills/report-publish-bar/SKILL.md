---
name: report-publish-bar
description: >-
  Bar for publishing an analytics report or dashboard: reads only from tested
  marts, metrics match locked definitions, builds and deploys cleanly, frames
  anomalies as questions not accusations, states scope and sources, and leaks
  no personal or internal details. Use before any report or dashboard goes on
  a shared or public URL.
license: MIT
metadata:
  phase: "6-ship"
  layer: L1
---
# Report publish bar

## Data
1. Every chart and table binds to a mart or approved export, never a raw file.
2. Upstream `pipeline-ship` passed on the same data snapshot.
3. Every named metric matches a definition locked by `metric-definition-gate`. Spot-check at least one headline number against the mart query.
4. Counts, totals, and freshness or snapshot dates written in prose are rendered from marts or run-audit tables at build time, not hardcoded. Spot-check at least one prose number and the snapshot date against the mart query.

## Build and deploy
5. The report build succeeds in CI.
6. The deploy URL returns 200 and key pages render real numbers (check after client-side rendering, not just the server stub).
7. Filters and date ranges that change the numbers are labeled; an empty filter state shows a plain message, not a blank chart.

## Framing
8. Anomalies are leads to investigate, never claims of wrongdoing about a named party.
9. The page states the data domain, the sources with attribution, the snapshot date, the grain of the main tables, and known limits.

## Privacy and hygiene
10. No secrets, tokens, internal tool names, local paths, warehouse ids, or handoff notes on the page or in its metadata.
11. No personal data and no names of people the report does not intend to publish.
12. Grep the built output for the team's denylist before deploy.

## Fail closed
Empty marts, broken deploy, metric drift, accusatory framing, missing scope, or any leak: do not publish. Pair with `ship-verify` for the deploy itself.
