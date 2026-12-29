---
name: repo-brief
description: >-
  Produce a compact, secret-free snapshot of a data repository (sources,
  models, grains, orchestration, warehouse targets, build and test commands,
  conventions) so another agent can review or change it without reading
  everything. Use before handing an unfamiliar dbt, SQL, or pipeline repo to
  a builder, reviewer, or architect.
license: MIT
metadata:
  phase: "1-discovery-and-spec"
  layer: L1
---
# Repo brief

## When to use

- An agent is about to work in a data repo it hasn't seen
- A reviewer needs context without the builder's whole history

## Steps

- [ ] **Exclude secrets first:** `.env*`, `profiles.yml` with credentials, key files, warehouse tokens, and anything in `.gitignore`
- [ ] Generate a packed snapshot with an ignore-aware repo packer if one is available (for example `npx repomix@latest`), or write the brief by hand:
  - [ ] Purpose (from the README, in one paragraph)
  - [ ] Directory tree, two levels deep, with generated folders (`target/`, `dbt_packages/`, `logs/`) excluded
  - [ ] Sources, staging, intermediate, and marts; name the published grains if YAML already states them
  - [ ] Orchestration: where DAGs or jobs live, and whether schedules are enabled
  - [ ] Warehouse targets: dev, CI, production schema names as they appear in non-secret config
  - [ ] Build, test, lint, and run commands (`dbt build`, `sqlfluff lint`, orchestrator test commands)
  - [ ] Conventions: adapter, dbt version, SQL dialect, naming, branching, commit style
  - [ ] Where seeds, snapshots, metrics, and docs live
  - [ ] Known gotchas from the README, CONTRIBUTING, or ADRs
- [ ] If the pack is huge, fall back to the README, `dbt_project.yml`, `packages.yml`, and the tree
- [ ] Hand off the file path plus a one-paragraph intent (what to look for or change). Don't paste huge packs into chat.

## Done means

The receiving agent can find the right models, run the build on a named target, and knows which tables are published, and no secrets are in the brief.

## Anti-patterns

- Packing credentials, connection strings, or private data
- Using a brief instead of a clone when the task needs edits or test runs
- Omitting the warehouse target, so the next agent builds against production by accident
