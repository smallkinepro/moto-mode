# Destructive operations

Before any `rm -rf`, `DROP`, `TRUNCATE`, partition overwrite, full refresh of a published incremental model, `DELETE` without a dry-run count, `git reset --hard`, `git push --force`, migration, or bulk update:

1. **Name the target exactly.** Database, schema, table, partition, and predicate. No globs or variables you have not printed first.
2. **Dry run.** List what will be affected (`--dry-run`, `SELECT count(*)` with the same `WHERE`, row counts of the partition to overwrite, `git log` of commits to be dropped).
3. **Backup or reversal path.** Snapshot, clone, time-travel, or export first. Write down how to undo it, including how consumers will be pointed back at the last good publish.
4. **Approval.** Shared branches, production data, published tables, or anything outside the workspace need a human yes (see `approval-gates.md`).
5. **Verify after.** Show the post-state matches the intent: remaining row count, grain tests, and a consumer query.

Prefer reversible alternatives: archive over delete, clone over drop, new schema over in-place rebuild, `--force-with-lease` over `--force`, additive columns over drops, expand-contract over rename-in-place.
