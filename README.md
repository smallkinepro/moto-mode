# moto-mode

**Rules, gates, and verify loops for AI agents doing data and analytics engineering.**

[![ci](https://github.com/smallkinepro/moto-mode/actions/workflows/ci.yml/badge.svg)](https://github.com/smallkinepro/moto-mode/actions/workflows/ci.yml)
![license: MIT](https://img.shields.io/badge/license-MIT-blue)

AI coding agents are fast and confidently wrong. On data work that shows up as a green `dbt build` that served a duplicated grain, a stale mart, or a metric whose definition drifted. A better prompt does not fix that. Structure does: each role has one job, every stage ends at a gate that needs evidence, and every failure turns into a written rule so it happens once. This repo is that structure for ingestion, pipelines, warehousing, SQL/dbt modeling, data quality, lineage, metrics, and reporting, packaged so any agent (Cursor, Claude Code, Codex, or anything that reads `AGENTS.md` or Agent Skills) can use it.

## Principles, practices, and standards

These are the rules this repo is built to enforce. Each one is checkable.

| Principle | Practice | How you check it |
|---|---|---|
| Grain is a contract | Declare what one row represents, and the key columns that implement it, before writing SQL. | Model YAML states the grain. One-column keys have `unique` + `not_null`. Composite keys have a combination uniqueness test plus `not_null` on each key column. |
| Raw data is immutable | Land extracts as received. Corrections happen in staging models. | Raw tables or files are append- or snapshot-only. No in-place edits in the diff. |
| Provenance on every load | Record source, pulled-at time, row count, and a content hash or etag. | Provenance table or file quoted in the handoff. Reloading the same snapshot does not duplicate rows. |
| Layered transforms | The dbt `staging` layer is 1:1 with the source. Intermediate re-grains and isolates logic. Marts are the business grain. Reports read marts only. | No `source()` outside staging. The final output of each model lists columns explicitly. Report SQL references marts. |
| Tests match the claim | Grain tests on every published model. `relationships` on foreign keys that must resolve. `accepted_values` on closed domains. Custom tests for named business rules. | `pipeline-ship` lists the tests that ran. A bug-fix regression test fails on the unfixed revision. A new test is shown to catch a bad row. |
| Freshness is measured | Currentness is a date compared to an SLA, not a successful job. | `data-quality-verify` or `ship-verify` quotes `max(event_time)` or the snapshot date against the SLA. |
| Metrics are defined once | Name, grain, filters, time grain, unit, owner, expression, worked example. | `metric-definition-gate` passed. Two reports with the same metric name share the definition. |
| Publish atomically | Build and test in a publish-candidate schema, then swap onto the published names. A failed run leaves the last good publish. | Swap is gated on success. Consumers can still query the previous publish after a failed run. |
| Pipelines are idempotent | Re-running the same window does not duplicate. Backfills have a window, cost, and rollback. | `orchestration-ship` re-run counts. Production backfill has recorded approval. |
| Breaking change is expand-contract | List consumers, add the new contract, migrate, then drop. | `schema-contract-gate` lists downstream models, metrics, and reports. |
| Quality is named | Check accuracy, completeness, consistency, credibility, and currentness on the snapshot under review. | `data-quality-verify` quotes the queries and the failing keys. |
| Evidence before done | Command, commit SHA, target, and output. A compile is not a warehouse run. | Handoff quotes real output. Missing checks are listed as gaps, not marked passed. |
| Humans approve irreversible, costly, or public actions | Drops, production backfills, schedules, public datasets, spend, grants. | `guardrails/approval-gates.md`. A task description is not approval. |
| Cost is bounded | Sample in development. Full scans and schedules need a reason and, when required, approval. | PR notes bytes or credits when a metered warehouse ran. Schedules default off. |
| Failures become skill edits | A wrong number after "done" updates the skill or rule that should have caught it. | Next similar handoff names the updated skill. See `docs/maintaining.md`. |

### Standards this repo draws on

Cited as sources of vocabulary and practice, not as a claim of certification.

- **Kimball dimensional modeling.** Declare the grain first; the grain is a binding contract; facts must be true to the grain. Used in `rules/data-dbt.md` and `spec-lock-pass`. See [Declaring the grain](https://www.kimballgroup.com/2003/03/declaring-the-grain/) and the [Kimball grain technique](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/).
- **dbt Labs project structure.** Staging, intermediate, and marts layers, with staging as the only place that uses `source()`. Used in `rules/data-dbt.md`. See [How we structure our dbt projects](https://docs.getdbt.com/best-practices/how-we-structure/1-guide-overview). Built-in data tests `unique`, `not_null`, `accepted_values`, and `relationships` are applied where each one fits ([dbt data tests](https://docs.getdbt.com/docs/build/data-tests)).
- **ISO/IEC 25012:2008** data quality model. `data-quality-verify` checks accuracy, completeness, consistency, credibility, and currentness on the snapshot. See [ISO/IEC 25012:2008](https://www.iso.org/standard/35736.html).
- **DAMA-DMBOK.** Mapped here as: governance → locked specs and `guardrails/approval-gates.md`; modeling → grain and layers in `rules/data-dbt.md`; quality → `data-quality-verify`; metadata → model and metric docs; warehousing and BI → `pipeline-ship` and `report-publish-bar`; security → `guardrails/secrets.md` and the no-personal-data rule in `data-ingest-gate`. See [DAMA-DMBOK](https://dama.org/learning-resources/dama-data-management-body-of-knowledge-dmbok/).
- **FAIR Guiding Principles** (Wilkinson et al., *Scientific Data*, 2016). Mapped here as: reusable and licensed sources in `data-ingest-gate`; provenance on every load; published models and metrics documented so another analyst can reuse them. See [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18).
- **Agent Skills specification.** Each skill is a folder with `SKILL.md`, `name` equal to the folder, and a description that says what it does and when to use it. See [agentskills.io](https://agentskills.io) and [`docs/maintaining.md`](docs/maintaining.md).

## The workflow

```mermaid
flowchart LR
  I[Intake] --> S[Spec lock]
  S -->|spec-lock-pass| B[Build]
  B -->|build-ship| V[Verify]
  V -->|review + quality| SH[Ship]
  SH -->|ship-verify| D((Done))
  V -. fail .-> B
  V -. repeat failure .-> R[Retro]
  SH -. correction .-> R
  R -->|update skill or rule| S
```

Every arrow is a gate that must pass with evidence (command, commit SHA, target, output) before work moves on. Details in [`workflows/`](workflows/).

## What's inside

| Path | What it is |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Entry point: team model, gates, where things live |
| [`rules/`](rules/) | Always-on rules: global, pipelines, data/dbt, docs |
| [`workflows/`](workflows/) | Intake, spec lock, build, verify, ship, retro |
| [`guardrails/`](guardrails/) | Approval gates, secrets, destructive ops, public safety, cost limits |
| [`skills/`](skills/) | 12 [Agent Skills](https://agentskills.io) (SKILL.md), validated in CI |
| [`seats/`](seats/) | Role templates: chief of staff, data architect, data engineer, analytics engineer, reviewer |
| [`docs/maintaining.md`](docs/maintaining.md) | How to validate skills, render rules, and edit after a failure |

## Quick start (60 seconds)

**Cursor**
```bash
npx skills add smallkinepro/moto-mode          # installs skills/
git clone --depth 1 https://github.com/smallkinepro/moto-mode /tmp/moto-mode
mkdir -p .cursor/rules && cp /tmp/moto-mode/.cursor/rules/*.mdc .cursor/rules/
```
(The `.mdc` files are generated from `rules/` by `scripts/render_rules.py`.)

**Claude Code**
```text
/plugin marketplace add smallkinepro/moto-mode
```
or copy skills by hand: `cp -r skills/* ~/.claude/skills/`

**Codex and other AGENTS.md agents**
```bash
curl -fsSLO https://raw.githubusercontent.com/smallkinepro/moto-mode/main/AGENTS.md
npx skills add smallkinepro/moto-mode
```

Then ask your agent to "run pipeline-ship" before it calls a refresh green, and "run ship-verify" after publish before it tells you consumers can use the data.

## Updating installed skills

Installed skills are copies, so they do not change when this repo does. To refresh them:

```bash
npx skills update            # skills installed with npx skills add
```

For Claude Code, update the `moto-mode` marketplace and plugin from the plugin manager. If you copied skills or `.mdc` rules by hand, copy them again from a fresh clone, and re-copy `.cursor/rules/*.mdc` after rule changes.

## Skills

| Job | Skills |
|---|---|
| Lock the spec | `grill-me`, `spec-lock-pass`, `metric-definition-gate` |
| Land and orchestrate | `data-ingest-gate`, `orchestration-ship` |
| Author, before review | `build-ship` |
| Call a refresh green | `pipeline-ship`, `schema-contract-gate` |
| Independent review | `code-review-checklist`, `data-quality-verify` |
| Publish a report, then confirm consumers can read it | `report-publish-bar`, `ship-verify` |

## Design decisions

| Decision | Why | Tradeoff |
|---|---|---|
| Gates need evidence, not a "looks good" | Agents report success they didn't check; a SHA, a target, and quoted counts can't be faked by tone | Slower handoffs; every stage costs a few extra queries |
| One job per role | Narrow roles are easier to verify and harder to drift | More handoffs; small tasks feel heavy (merge roles for solo work) |
| Author never reviews its own work | Self-review repeats the same blind spots | Needs a second agent or human pass |
| Skills, not giant system prompts | Loaded on demand, portable across agents, lintable against a spec | Agents must be told to use them; discovery depends on good descriptions |
| Failures become skill edits | A lesson kept only in chat history is lost next session | Skill sprawl, so the rule is to edit the parent skill before adding one |
| Humans approve irreversible actions | Public, paid, scheduled, and destructive warehouse steps can't be undone | The team waits on a person, so batch approvals into slices |
| Rules in plain Markdown, rendered per agent | One source of truth, no vendor lock-in | A render step to maintain |
| Denylist stored as a CI secret | The list of sensitive terms is sensitive itself | Contributors can't run the exact scan locally |

## Case study

### A dbt-on-DuckDB pipeline gate
A small analytics pipeline on public data kept passing `dbt build` while serving stale or partial marts. The `pipeline-ship` gate adds grain tests on every model, row-count bands, a max-date freshness check, and a rule against unapproved schedules. When a new DuckDB major version shipped ahead of the hosted warehouse's client support, the rule "pin the engine, bump in its own PR" caught it before a broken refresh.

## License

[MIT](LICENSE). Use it, fork it, adapt it.

## About

Built by **David Shimamoto**. I use this stack to run my own team of AI coding agents on data and analytics engineering work.
[LinkedIn](https://www.linkedin.com/in/davidshimamoto)
