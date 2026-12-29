# Intake

**Owner:** chief of staff. **Output:** a ticket with acceptance checks and an owner.

1. Restate the request in one sentence, in the requester's words where possible.
2. If the request is vague or its decisions depend on each other, run `grill-me` with the human before writing the ticket. Typical open decisions: grain, source of truth, metric definition, time zone, late-arriving data, personal data, consumers, freshness SLA.
3. Classify: new source, new or changed model, metric change, pipeline or schedule change, backfill, report, bug, research, or ops.
4. New projects need a plan approved by the human before anything is built: goal, prior art, sources, grain, architecture, roles, gates, risks, first slice.
5. Write the ticket: goal, scope in and out, published grain and key columns if known, observable checks (counts, grain, freshness, metric values), dependencies with owners, sequence, and the gate skill the owner will run. If grain or sources are unknown, the ticket is not ready; send it through spec lock.
6. Slice large work into verifiable units. Each slice gets its own approval if the human asked for slice-by-slice.
7. Assign one owner. Name the gate skill they will run.

**Stop if:** the request touches anything in `guardrails/approval-gates.md` without explicit approval.
