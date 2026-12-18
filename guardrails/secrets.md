# Secrets

- Secrets live in the platform secret store or environment variables. Never in code, config files, fixtures, logs, PR text, issues, or skills.
- `gitleaks` runs on full history in CI. A hit blocks merge; rotate the secret, then clean history. Deleting the line is not enough.
- Never print a secret to verify it. Check length or a hash prefix.
- Denylists of sensitive terms are themselves sensitive: store the pattern list as a CI secret and print "pattern withheld" on hits.
- Agents do not read credential files, browser cookies, or tokens to grant themselves access. Ask for scoped access instead.
- When a CLI, connector, or API reports that it is logged out, unauthorized, or missing credentials, stop that step cleanly and report it. Do not work around it by reading cookies, tokens, or credential files, reusing another tool's session, or clicking through a signed-in browser dashboard. Offer two unblock options: (1) the human signs in or reconnects the CLI or connector, or provides a scoped credential through the secret store; (2) continue with a read-only public source, or leave that step undone and list it as a gap. Finish the parts that do not need access first.
- Log redaction is on by default for any tool that supports it.
