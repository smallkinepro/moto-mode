---
description: Always-on rules for every agent and every data or analytics task
alwaysApply: true
---
# Global rules

## Evidence over claims
- Never say done, green, published, or passing without the command you ran, the commit SHA, the target (dev, CI, or warehouse), and the output. If you could not run a check, say so plainly; do not mark it passed.
- Quote real output: row counts, max dates, test names, and failing rows. Do not paraphrase a test result into a success.
- A green compile or a green local sample is not a green warehouse run. Name the target that actually executed.

## Grain, provenance, and immutability
- Every published model states its grain in one sentence, names the key columns, and has uniqueness and not-null tests on that key. Composite keys are tested as a combination.
- Raw data is immutable. Fix it in staging models, never by editing the landed file or raw table.
- Every load records source, pulled-at time, row count, and a content hash or etag.

## Scope
- Do the task you were given. Out-of-scope findings go in the handoff as follow-ups, not into the diff.
- A spec change is a spec change: update the spec (grain, metric definition, source, SLA) and get it re-approved before building it.
- Prefer the smallest diff that meets the acceptance checks. Delete before you add.

## Ask before
- Anything listed in `guardrails/approval-gates.md`: spending money, sending messages as a person, deleting outside the workspace, making a dataset or report public, adding schedules, dropping or truncating production tables, running a production backfill, force-pushing.
- Reversible local work on a dev target does not need a question. Do it and report it.

## Secrets and safety
- No secrets, connection strings, or personal data in code, logs, commits, PR text, fixtures, or skills. Read `guardrails/secrets.md`.
- No destructive warehouse commands without the checks in `guardrails/destructive-ops.md`.

## Handoffs
Every handoff names: what changed, the SHA or run id, the target, which gate skill ran and its result (with quoted counts and dates), known gaps, and the next owner.

## Learning
- A correction from a human or a failed gate becomes a skill or rule update, not a chat memory. See `docs/maintaining.md`.
- Skills are generic recipes. Project names, people, warehouse ids, and table names go in the task, never in a skill.
