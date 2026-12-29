---
name: data-ingest-gate
description: >-
  Gate before downloading, extracting, or loading any external dataset: confirm
  the source is public or licensed, terms allow the use, it holds no personal
  data, schema is declared, and provenance (URL, time, row count, hash) is
  recorded. Use before any new source lands in a warehouse, lake, or raw schema.
license: MIT
metadata:
  phase: "3-build"
  layer: L1
---
# Data ingest gate

All checks must pass. If any is unclear, stop the load and escalate. Do not almost-ship a borderline source.

## Checks
1. **Public or licensed by design.** Prefer official open-data APIs and bulk downloads. Record the canonical URL and the license or terms link.
2. **No personal data.** Aggregate or entity-level only. Reject anything with identifiers for individuals unless it is labeled synthetic and a human approved it.
3. **Terms and robots.** Prefer machine-readable endpoints. No HTML scraping of sites whose terms forbid it.
4. **Declared schema.** Expected columns, types, and grain of the raw extract are written down before the first load. Unexpected columns or type changes fail the load or land in quarantine; they are not dropped silently.
5. **Idempotent snapshot.** Write `pulled_at`, source URL, content hash or etag, and row count to a provenance table or file. Reloading the same snapshot must not duplicate rows.
6. **Raw is immutable.** Land the extract as received. Cleaning happens in staging models.
7. **Secrets.** API keys come from the environment and never appear in logs or commits.
8. **Size and cost.** Note the download size and any metered cost; sample first in development.
9. **Freshness expectation.** Record how late the source is allowed to be, so orchestration can fail the run when it is stale.

## Done means
Provenance recorded, raw table or file written, row count and schema quoted, freshness expectation named, and this gate named in the handoff.

## Anti-patterns
- Loading first and checking the license later
- Overwriting yesterday's raw file in place
- Treating a successful HTTP download as proof the schema matches
