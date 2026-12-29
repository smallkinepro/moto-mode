# Public safety

Run before a repo, site, dataset, extract, report, or package goes public. Every item must pass.

## Identity and contact
- [ ] Only the names and links the owner chose to publish appear.
- [ ] No personal email addresses. Commits use the host's noreply address as author and committer, and no `Co-authored-by:` trailer carries a personal address (check `git log --format='%ae %ce' | tr ' ' '\n' | sort -u` and `git log --format='%B' | grep -i '^co-authored-by:' | sort -u`).
- [ ] Merge with rebase-merge, not squash-merge. A squash merge made on GitHub creates a new commit whose author email is the merger's web commit email, which is the primary email unless "Keep my email addresses private" is on. That can put a personal address on the default branch even when every branch commit used noreply. Rebase-merge keeps each commit's original author.
- [ ] Host deploy checks that key on the commit author (for example a hosting platform's team commit-author check) are handled in the host's account settings, such as linking the Git account there. Never switch commits to a personal email to satisfy a deploy check.
- [ ] Images have EXIF stripped.

## Internal details
- [ ] No internal agent or role names, agent ids, or UUIDs from the team's tooling.
- [ ] No private repo names, internal hostnames, warehouse account ids, local paths, or chat channel names.
- [ ] No employer, client, or customer names, and nothing derived from their work.

## Data
- [ ] Published extracts and reports contain no personal data and no direct identifiers, unless a human approved a labeled synthetic or already-public dataset.
- [ ] Small cells that could re-identify an entity are suppressed or aggregated, and the rule is stated.
- [ ] Sources are attributed, and the license allows redistribution.

## Content
- [ ] No secrets (gitleaks clean on full history).
- [ ] Denylist scan clean (patterns kept in a CI secret).
- [ ] Examples use generic or public data only.
- [ ] Licenses of copied material are compatible and attributed.

## History
- [ ] Fresh history or audited history: every commit passes the checks above, not only the tip.

A human signs off on this checklist and gives the final yes to flip visibility.
