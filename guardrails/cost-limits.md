# Cost limits

- Every agent task has a budget: wall-clock time, tool calls, tokens, or warehouse credits. State it in the ticket for anything large.
- Usage limits are a stop signal. When a team-wide limit is near, the chief of staff pauses non-critical work and says so; agents do not start new work until resumed.
- No paid tools, plans, warehouse tiers, or API tiers without approval. Free tiers that auto-upgrade count as paid.
- CI: cache aggressively, set timeouts on every job, and cancel superseded runs. CI builds sampled or disposable schemas, not full production scans.
- Data: sample in development. Full scans on metered warehouses need a reason in the PR and, when the scan is large, approval.
- Schedules default off. A recurring job is an ongoing cost and needs approval.
- Backfills estimate bytes scanned and runtime before they run. A backfill that exceeds the ticket budget stops and asks.
- Report spend in the handoff when a task used a metered warehouse, API, or orchestrator.

## Free-tier warehouses and managed databases

- Free tiers of managed warehouses and databases commonly pause or throttle after inactivity or after a credit cap. A paused warehouse makes refreshes fail even though nothing was deployed.
- Record for each free-tier warehouse: the provider, the inactivity or credit window, and where the pause shows up.
- **Restore runbook:** a human resumes or restores the project if the agent is not signed in, wait until it reports healthy, then re-run `pipeline-ship` smoke checks and `ship-verify`.
- **Keep-alive:** if keeping it awake matters, propose a scheduled ping as a new schedule, which needs approval (`approval-gates.md`). Do not add one on your own. Otherwise, expect the pause and keep the restore steps written down.
- Upgrading to a paid tier to avoid pausing is a spend decision and needs approval.
