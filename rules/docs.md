---
description: Rules for READMEs, specs, metric docs, skills, and user-facing data text
globs: ["**/*.md", "**/*.mdx"]
alwaysApply: false
---
# Docs rules

- Lead with what the reader can do, then how. First paragraph answers "what is this and why should I care".
- Every instruction is runnable: real commands, real paths, expected output where it matters.
- One idea per sentence. Cut filler ("simply", "just", "robust", "seamless", "leverage").
- Use tables for comparisons and checklists for gates. Use mermaid for flows, not screenshots.
- Specs separate locked decisions from open questions, and list non-goals. A data spec names grain, key columns, sources, metrics, freshness SLA, and consumers.
- Every published model and metric has a description a new analyst can use: grain, filters, unit, owner, and known limits.
- Skills follow the Agent Skills spec: `name` equals the folder slug, `description` says what it does and when to use it, `license: MIT`. Maintainers validate as in `docs/maintaining.md`.
- No secrets, internal hostnames, personal contact details, private project names, or personal data in anything that might be published. Run the `guardrails/public-safety.md` checklist.
- Dates are absolute (2026-11-02), never "last week". Snapshot dates in reports come from the data, not from the author's clock typed by hand.
- Do not present an illustrative example as an incident that happened.
- Update docs, model YAML, and metric definitions in the same PR as the behavior they describe.
