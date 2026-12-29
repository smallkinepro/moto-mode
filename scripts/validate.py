#!/usr/bin/env python3
"""Structural checks: required skeleton paths, skill name == folder, license MIT."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = ["AGENTS.md", "README.md", "LICENSE", "rules/_global.md", "rules/pipelines.md",
            "rules/data-dbt.md", "rules/docs.md", "docs/maintaining.md", "workflows",
            "guardrails", "seats", "skills"]
STALE = ["rules/software.md", "skills/design-qa", "skills/native-game-headless-verify",
         "skills/agent-design-bar", "skills/agent-skill-spec-check", "skills/specialty-skill-tree",
         "skills/skill-evolution-after-failure", "skills/repo-brief", "skills/oss-scout-gate",
         "skills/ticket-acceptance-criteria", "skills/upstream-oss-contribution",
         "seats/builder.md", "seats/designer-researcher.md"]
errors = [f"missing: {p}" for p in REQUIRED if not (ROOT / p).exists()]
errors += [f"stale path still present: {p}" for p in STALE if (ROOT / p).exists()]
for skill in sorted((ROOT / "skills").glob("*/")):
    f = skill / "SKILL.md"
    if not f.exists():
        errors.append(f"{skill.name}: no SKILL.md"); continue
    m = re.match(r"---\n(.*?)\n---\n", f.read_text(), re.S)
    if not m:
        errors.append(f"{skill.name}: no frontmatter"); continue
    name = re.search(r"^name:\s*(\S+)", m.group(1), re.M)
    if not name or name.group(1) != skill.name:
        errors.append(f"{skill.name}: name != folder")
    if not re.search(r"^description:", m.group(1), re.M):
        errors.append(f"{skill.name}: no description")
    if not re.search(r"^license:\s*MIT\s*$", m.group(1), re.M):
        errors.append(f"{skill.name}: license is not MIT")
for e in errors:
    print("ERROR", e)
print(f"{len(errors)} error(s)")
sys.exit(1 if errors else 0)
