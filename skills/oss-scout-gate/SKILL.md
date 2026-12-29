---
name: oss-scout-gate
description: >-
  Classify an open-source data library, connector, dbt package, warehouse
  tool, or method as adopt, skill, build, or skip, with a duplicate check and
  a license and maintenance review. Use when researching prior art or
  evaluating a new dependency for ingest, transform, quality, lineage, or
  orchestration, so the team neither adopts duplicates nor misses real leverage.
license: MIT
metadata:
  phase: "1-discovery-and-spec"
  layer: L1
---
# OSS scout gate

## When to use

- Researching prior art for a data spec
- Someone proposes a new connector, dbt package, quality framework, or orchestrator plugin
- A periodic scan of upstream releases (adapters, dbt, SQLFluff, warehouse clients)

## Steps

For each candidate:

- [ ] **Map to a real need:** a current spec, ticket, or recurring pain (load this source, test this grain, emit lineage). No need means skip or park.
- [ ] **Duplicate check:** search existing packages, macros, connectors, and skills first
- [ ] **License:** permissive (MIT, Apache-2.0, BSD) is fine. Copyleft or unclear licenses get escalated.
- [ ] **Health:** last release, open security issues, maintainer activity, adapter compatibility with the pinned warehouse client
- [ ] **Security:** reject anything that sends warehouse credentials or row data somewhere unexpected, or has unexplained network access
- [ ] **Data handling:** confirm it does not require personal data or production credentials for a local trial
- [ ] **Classify:**
  - **Adopt:** take the library or package, and note the effort and migration
  - **Skill:** it's really a reusable procedure, so write or update a skill
  - **Build:** small and core enough to own (a project-specific macro, a one-source loader)
  - **Skip:** a duplicate, the wrong layer, unmaintained, or risky
- [ ] **Scope the adoption:** dev-only or production, and what changes and what doesn't

## Research hygiene

- [ ] **Timebox:** set a time or tool-call budget for the pass before starting. When it runs out, stop and write up what you have, with the unchecked items listed.
- [ ] **Separate verified from unverified:** mark each finding **verified end to end** (you ran it or reproduced it) or **read-only / unverified** (from docs, READMEs, or search results only). Never present a read-only finding as tested.
- [ ] **Source URLs:** every finding links its source (repo, release notes, docs page).
- [ ] **Blocked access:** if a source needs a login you do not have, stop that step and follow `guardrails/secrets.md`; do not borrow sessions or tokens.

## Output format

| Candidate | Class | Why (one line) | License | Last release | Effort | Verified? | Source |
|---|---|---|---|---|---|---|---|

## Done means

A short digest the owner can approve line by line. Adoptions become tickets. The scout doesn't assign or start the build.

## Anti-patterns

- Adopting because it's popular, without a mapped need
- Shipping a second quality framework that does what existing dbt tests already do
- Trying a connector against production credentials during the scout
