---
name: upstream-oss-contribution
description: >-
  Contribute a change to a data open-source repository you do not own (dbt
  packages, adapters, SQL linters, warehouse clients, orchestrator providers):
  work on a fork only, follow the target repository's AGENTS.md and
  CONTRIBUTING.md over local defaults, check author, committer, and
  Co-authored-by emails, test the oldest supported runtime versions, open pull
  requests as drafts, and get a human yes for each upstream pull request,
  issue, or review reply. Use before preparing, opening, or updating any
  upstream contribution.
license: MIT
metadata:
  phase: "4-build"
  layer: L1
---
# Upstream OSS contribution

Contributing upstream posts publicly under the owner's name and is reviewed by maintainers you do not control. Treat every upstream post as an approval-gated action.

## When to use

- Preparing a fix, feature, or docs change for a data tool repository the owner does not own
- Updating an existing upstream pull request after review
- Opening an upstream issue or replying on an upstream pull request or issue

## Steps

- [ ] **Fork only.** Push branches to the owner's fork (`git remote -v` shows the fork as the push remote). Never push a branch to the upstream repository.
- [ ] **Their rules first.** Read the target repository's `AGENTS.md`, `CONTRIBUTING.md`, pull request template, and CI config. Where they differ from local defaults, the target repository wins. Note any required sign-off, commit message style, changelog entry, or test command.
- [ ] **Smallest change.** One concern per pull request, with tests that fail without the change.
- [ ] **No production data.** Fixtures use public or synthetic rows. Do not paste warehouse query output that contains real entities.
- [ ] **Identity check.** Author email (`%ae`), committer email (`%ce`), and every `Co-authored-by:` trailer use the owner's noreply address. Coding agents often add a trailer of their own, so check the bodies too:
  ```bash
  git config user.email                                   # must be the noreply address before committing
  git log --format='%h %ae %ce' <upstream>/<base>..HEAD
  git log --format='%B' <upstream>/<base>..HEAD | grep -in '^co-authored-by:' || true
  ```
  Any personal or unknown email means stop and rewrite the commits on the fork before pushing. Do not print the offending address in public.
- [ ] **Supported versions.** Run the test suite on the oldest runtime versions the project still supports, not only the newest installed one. Example: if the project supports dbt 1.10 through 1.12, run the tests on 1.10 as well as 1.12. If it supports more than one warehouse adapter, say which adapters actually ran.
- [ ] **Draft first.** Open the pull request as a draft from the fork. Mark it ready for review only after the fork's CI is green and the checks above pass.
- [ ] **One approval per item.** Before every upstream pull request, issue, or review reply is posted, get an explicit human yes for that specific item, with the exact text to post. Approval for one item does not cover the next, and approval to prepare a change is not approval to post it.
- [ ] **Public-safe text.** Titles, descriptions, commits, and replies pass `guardrails/public-safety.md`: no internal names, private repositories, local paths, warehouse account ids, employer or client details, or personal email addresses.

## Done means

The branch exists only on the fork, the target project's contributing rules were followed, the identity check is clean on author, committer, and trailers, the supported versions were tested with output recorded, the pull request was opened as a draft, and each upstream post has its own recorded approval.

## Anti-patterns

- Pushing a topic branch to the upstream remote
- Following local defaults that contradict the target repository's contributing guide
- Checking only the author email and missing a committer or `Co-authored-by` address
- Testing only the latest runtime version or a single adapter
- Opening a ready-for-review pull request, or posting an issue or reply, without a per-item yes
