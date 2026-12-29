---
name: metric-definition-gate
description: >-
  Lock a metric before it is used in a report or dashboard: name, grain,
  filters, time grain, unit, owner, SQL or semantic-layer expression, and a
  worked example with expected values. Use when defining a new metric,
  changing an existing one, or when two reports disagree on the same name.
license: MIT
metadata:
  phase: "2-spec"
  layer: L1
---
# Metric definition gate

A metric name without a definition is a rumor. Lock the definition before anyone charts it.

## Required fields

1. **Name.** Stable, unique in the project.
2. **Business meaning.** One sentence a consumer can use.
3. **Grain.** What one value represents (for example, one calendar day in UTC for all completed orders).
4. **Filters.** Included and excluded rows, written as conditions.
5. **Time grain and time zone.** Day, week, month; which timestamp; which zone; how late data is handled.
6. **Unit.** Count, currency, ratio, duration. For ratios, name numerator and denominator.
7. **Expression.** SQL or the semantic-layer definition, pointing at marts, never at raw tables.
8. **Owner.** The role that can approve a change.
9. **Worked example.** A small fixture or a warehouse slice with the expected value, so a reviewer can recompute it.

## Checks

- [ ] Two metrics with the same name do not exist with different filters.
- [ ] The expression reads marts (or approved intermediate models named in the spec), not raw sources.
- [ ] Additive metrics stay additive at the declared grain. A ratio is not summed.
- [ ] Period-over-period versions of the metric use a spine, not a bare `lag()`.
- [ ] Changing a locked definition is a spec change: new version, consumers listed, reports updated in the same slice or ticketed.
- [ ] The worked example was recomputed and the expected value quoted.

## Done means

The definition is written in the repo, the worked example matches, and the owner has approved that version. Reports that use the metric name bind to this definition.

## Anti-patterns

- "Revenue" with no filters, time zone, or grain
- Copying a chart formula into a second report and editing it there
- Changing the definition to make a dashboard match a stakeholder's memory
