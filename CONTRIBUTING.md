# Contributing

Contributions are reviewed by the repository maintainer before they are accepted.

## Before opening a pull request

- Check the existing catalog for duplicate or overlapping skills.
- Read the [Skill Authoring Standard](docs/skill-authoring-standard.md).
- Keep each skill limited to one responsibility.
- Keep all repository documentation and skill instructions in English.
- Do not add an agent runtime, hosted service, orchestration application, or deployment infrastructure.

## Skill changes

A new or revised skill must include:

- Valid Agent Skills frontmatter.
- A precise purpose and activation description.
- Required and optional inputs.
- Ordered, actionable procedures.
- A defined output and format.
- Explicit constraints and failure handling.
- Clear tool and permission requirements.
- Necessary supporting files linked from `SKILL.md`.

Avoid vague instructions, unsupported capability claims, fabricated examples, and unnecessary documentation. Keep outputs defined by the skill concise and task-focused.

## Review and acceptance

Opening a pull request does not mean a contribution is accepted.

The repository maintainer reviews every contribution for scope, correctness, clarity, compatibility, licensing, and consistency with the Skill Authoring Standard. The maintainer may request changes, decline the contribution, or close the pull request.

Only the repository maintainer can approve and merge contributions. Do not merge your own contribution unless you are the repository maintainer.

## Pull request checklist

- [ ] The change is within the repository scope.
- [ ] The skill follows the Skill Authoring Standard.
- [ ] All documentation is in English.
- [ ] Instructions are specific and internally consistent.
- [ ] Facts, examples, links, and capability claims are supportable.
- [ ] Required supporting files are present and linked.
- [ ] No secrets, private data, or unlicensed assets are included.
- [ ] Relevant validation passes.
- [ ] The maintainer has reviewed and approved the change.
