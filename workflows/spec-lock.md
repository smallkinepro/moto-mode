# Spec lock

**Owner:** data architect. **Gate:** `spec-lock-pass`.

1. Scout prior art with `oss-scout-gate`: adopt, skill, build, or skip. Do not rebuild a connector, package, or metric that already exists.
2. If decisions are still open, run `grill-me`: interview the human in rounds over the decision tree, with a numbered recommendation for each question, until no open decision is left.
3. Write the spec: goal, consumers, sources, grain of each published model, metric definitions, freshness SLA, requirements as testable statements, non-goals, failure states (late source, empty load, schema drift), tunable numbers with defaults, locked vs open decisions.
4. Recommend an answer for every open question. Do not hand the human a blank choice.
5. Run `spec-lock-pass`. Fix every fail. If a metric is in scope, also run `metric-definition-gate`.
6. Get sign-off. Record who approved and when.

A locked spec changes only through this stage again.
