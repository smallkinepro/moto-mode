---
name: grill-me
description: >-
  Stress-test a data or analytics plan, spec, or design by interviewing the
  human in rounds over a decision tree. Each round asks every question whose
  prerequisites are settled, numbered, with a recommended answer, until no
  open decision is left. Use before locking a spec, or when grain, sources,
  metrics, SLAs, or consumers are still undecided.
license: MIT
metadata:
  phase: "1-discovery-and-spec"
  layer: L1
---
# Grill me

Adapted from Matt Pocock's `grill-me` and `grilling` skills ([mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling), MIT License, Copyright (c) 2026 Matt Pocock).

Turn a rough plan into settled decisions before anyone builds. Interview the human until there is a shared understanding, and recommend an answer to every question.

## When to use

- Before spec lock, when a plan still has open or dependent decisions
- The human asks to be grilled or stress-tested on a plan or design
- Intake finds a new source, metric, or pipeline whose grain, consumers, or constraints are not yet decided

## Data decisions that usually belong on the tree

Ask these only when they are on the frontier (prerequisites settled):
- What is the grain of each published model?
- Which source is the system of record when two sources disagree?
- What is the metric definition (filters, time grain, unit)?
- Which time zone and calendar does "day" mean?
- How late may the source be, and what happens when it misses the SLA?
- Does the source contain personal data?
- Who consumes the published tables, and what breaks if a column changes?
- Is this on-demand, or is a schedule required?

## Steps

1. **Map the decision tree.** Write down the plan's decisions. Each decision branches into the decisions that depend on it.
2. **Find the frontier.** The frontier is every decision whose prerequisites are already settled: the questions that can be asked now without guessing at answers not yet given.
3. **Ask one round.** Ask the whole frontier at once. Number each question and give your recommended answer. Word each question so that "yes" accepts the recommendation.
4. **Look up facts yourself.** If a question needs a fact from the repository, warehouse catalog, docs, or tools, find it. Do not ask the human for anything you could look up. The decisions belong to the human.
5. **Wait, then recompute.** Wait for the human's answers. Settled decisions push the frontier outward. Recompute it and ask the next round. A question that depends on another question still open in this round belongs to a later round.
6. **Stop at an empty frontier.** The session is done when every branch has been visited, every needed fact has been looked up, and nothing is left silently assumed.
7. **Record and confirm.** Write the settled decisions, each with the answer the human gave. Do not lock the spec or start building until the human confirms the shared understanding.

## Round format

```text
Q1 - <question title>: <question, with choices when there are a few>
Recommended: <your answer>

Q2 - <question title>: <question>
Recommended: <your answer>
```

## Done means

The frontier is empty, every settled decision is written down with its answer, and the human has confirmed the result. Hand that record to spec lock (`workflows/spec-lock.md`).

## Anti-patterns

- Asking every question at once, including ones that depend on unsettled decisions
- Asking a blank question with no recommendation
- Asking the human to look up a fact the agent can find
- Treating silence, or another agent's summary, as the human's answer
- Acting on the plan before the human confirms the shared understanding
- Starting to model before the grain is settled
