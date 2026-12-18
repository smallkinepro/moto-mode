# Cost limits

- Every agent task has a budget: wall-clock time, tool calls, or tokens. State it in the ticket for anything large.
- Usage limits are a stop signal. When a team-wide limit is near, the chief of staff pauses non-critical work and says so; agents do not start new work until resumed.
- No paid tools, plans, or API tiers without approval. Free tiers that auto-upgrade count as paid.
- CI: cache aggressively, set timeouts on every job, and cancel superseded runs.
- Data: sample in development. Full scans on metered warehouses need a reason in the PR.
- Schedules default off. A recurring job is an ongoing cost and needs approval.
- Report spend in the handoff when a task used a metered service.

## Free-tier managed databases

- Free tiers of managed databases commonly pause a project after a stretch of inactivity (often about 7 days). A paused database makes apps that depend on it fail even though nothing was deployed.
- Record for each free-tier database: the provider, the inactivity window, and where the pause shows up.
- **Restore runbook:** open the provider dashboard (a human does this if the agent is not signed in), resume or restore the project, wait until it reports healthy, then re-run the app's smoke and behavior checks (`skills/ship-verify/SKILL.md`).
- **Keep-alive:** if keeping it awake matters, propose a scheduled ping as a new schedule, which needs approval (`approval-gates.md`). Do not add one on your own. Otherwise, expect the pause and keep the restore steps written down.
- Upgrading to a paid tier to avoid pausing is a spend decision and needs approval.
