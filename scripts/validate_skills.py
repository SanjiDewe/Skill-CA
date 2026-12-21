#!/usr/bin/env python3
"""Lightweight validator for Skill-CA packages; uses only the Python standard library."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    values = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values

def main():
    errors = []
    skill_files = sorted(SKILLS.rglob("SKILL.md"))
    if not skill_files:
        errors.append("No SKILL.md files found under skills/.")

    for skill_file in skill_files:
        skill_dir = skill_file.parent
        relative = skill_dir.relative_to(SKILLS).as_posix()
        name = skill_dir.name
        text = skill_file.read_text(encoding="utf-8")
        metadata = parse_frontmatter(text)
        if metadata is None:
            errors.append(f"{relative}: missing or malformed YAML frontmatter")
            continue
        if not NAME_RE.fullmatch(name):
            errors.append(f"{relative}: directory name must be lowercase kebab-case")
        if metadata.get("name") != name:
            errors.append(f"{relative}: frontmatter name must match directory name")
        if len(metadata.get("description", "")) < 20:
            errors.append(f"{relative}: description is missing or too short")
        if len(text.splitlines()) < 25:
            errors.append(f"{relative}: SKILL.md is unexpectedly short; review completeness")

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validated {len(skill_files)} skill packages.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
