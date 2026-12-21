#!/usr/bin/env python3
"""Validate Skill-CA package structure and local Markdown references.

This is a deterministic repository check. It does not assess the quality of an
agent's behavior; see docs/real-agent-evaluation-protocol.md for that work.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
REQUIRED_SECTIONS = {
    "purpose": ("purpose",),
    "activation": ("when to use", "activation"),
    "inputs": ("required inputs", "inputs"),
    "procedure": ("procedure", "session flow"),
    "output": ("output",),
    "acceptance criteria": ("acceptance criteria",),
    "self-check": ("self-check", "self check"),
    "constraints": ("constraints", "boundaries"),
    "handoff": ("handoff",),
    "failure handling": ("failure handling",),
}


def parse_frontmatter(text):
    """Read the simple scalar fields used by Skill-CA without a YAML dependency."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    values = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            return None
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def check_local_links(markdown, source, errors):
    for target in LINK_RE.findall(markdown):
        target = target.strip()
        if not target or target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target_path = target.split("#", 1)[0].split("?", 1)[0]
        if not target_path:
            continue
        resolved = (source.parent / target_path).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        if not resolved.exists():
            errors.append(f"{source.relative_to(ROOT)}: broken local link: {target}")


def main():
    errors = []
    skill_files = sorted(SKILLS.rglob("SKILL.md"))
    if not skill_files:
        errors.append("No SKILL.md files found under skills/.")

    seen_names = set()
    for skill_file in skill_files:
        relative = skill_file.relative_to(ROOT).as_posix()
        name = skill_file.parent.name
        content = skill_file.read_text(encoding="utf-8")
        metadata = parse_frontmatter(content)
        if metadata is None:
            errors.append(f"{relative}: missing or malformed YAML frontmatter")
            continue
        if not NAME_RE.fullmatch(name):
            errors.append(f"{relative}: directory name must be lowercase kebab-case")
        if metadata.get("name") != name:
            errors.append(f"{relative}: frontmatter name must match directory name")
        if name in seen_names:
            errors.append(f"{relative}: duplicate skill name: {name}")
        seen_names.add(name)
        description = metadata.get("description", "")
        if len(description) < 20 or "\n" in description:
            errors.append(f"{relative}: description must be a concise scalar of at least 20 characters")

        headings = {
            re.sub(r"[^a-z0-9 ]", "", match.group(1).lower()).strip()
            for match in re.finditer(r"^#{2,3}\s+(.+?)\s*$", content, re.MULTILINE)
        }
        for label, aliases in REQUIRED_SECTIONS.items():
            normalized_aliases = [
                re.sub(r"[^a-z0-9 ]", "", alias.lower()).strip()
                for alias in aliases
            ]
            if not any(
                alias in heading
                for alias in normalized_aliases
                for heading in headings
            ):
                errors.append(f"{relative}: missing required section: {label}")

        check_local_links(content, skill_file, errors)

    for markdown_file in sorted(ROOT.rglob("*.md")):
        if ".git" not in markdown_file.parts:
            check_local_links(markdown_file.read_text(encoding="utf-8"), markdown_file, errors)

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validated {len(skill_files)} skill packages and local Markdown links.")
    print("Behavioral quality still requires real-agent evaluation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
