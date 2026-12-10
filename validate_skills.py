#!/usr/bin/env python3
"""Validate every SKILL.md in this repo against the Agent Skills format.

Checks, per skill folder:
  - SKILL.md exists and opens with YAML frontmatter (--- ... ---)
  - `name` is present, kebab-case, <= 64 chars, and matches the folder name
  - `description` is present, <= 1024 chars, and has no angle brackets
  - the body below the frontmatter is not empty

Usage:  python scripts/validate_skills.py [skills_dir]
Exit code is non-zero if any skill fails, so it can gate CI.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    block, body = text[4:end], text[end + 4 :]
    fields: dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields, body


def check_skill(skill_md: Path) -> list[str]:
    errors: list[str] = []
    parsed = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    if parsed is None:
        return ["missing or malformed YAML frontmatter"]
    fields, body = parsed

    name = fields.get("name", "")
    if not name:
        errors.append("missing `name`")
    elif not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"`name` must be kebab-case and <= 64 chars (got {name!r})")
    elif name != skill_md.parent.name:
        errors.append(f"`name` {name!r} does not match folder {skill_md.parent.name!r}")

    desc = fields.get("description", "")
    if not desc:
        errors.append("missing `description`")
    elif len(desc) > 1024:
        errors.append(f"`description` is {len(desc)} chars (max 1024)")
    elif "<" in desc or ">" in desc:
        errors.append("`description` must not contain angle brackets")

    if not body.strip():
        errors.append("empty body")
    return errors


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    skills = sorted(root.rglob("SKILL.md"))
    if not skills:
        print(f"No SKILL.md files found under {root}/")
        return 1

    failed = 0
    for skill_md in skills:
        errors = check_skill(skill_md)
        rel = skill_md.parent.relative_to(root)
        if errors:
            failed += 1
            print(f"FAIL  {rel}")
            for e in errors:
                print(f"      - {e}")
        else:
            print(f"ok    {rel}")

    print(f"\n{len(skills) - failed}/{len(skills)} skills valid")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
