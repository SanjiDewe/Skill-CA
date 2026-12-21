# Contributing to Skill-CA

Skill-CA is a skills-only library. Contributions should improve the quality, portability, clarity, or usefulness of individual skills and supporting resources.

## Before contributing

- Search the catalog to avoid duplicating an existing skill.
- Read [the skill authoring standard](docs/skill-authoring-standard.md).
- Keep each skill focused on one responsibility.
- Do not add an agent runtime, deployment service, or application framework.

## Adding a skill

1. Choose a concise lowercase kebab-case name.
2. Create `skills/<category>/<skill-name>/SKILL.md`.
3. Add valid YAML frontmatter with `name` and a specific `description`.
4. Write actionable instructions with clear inputs, procedure, output expectations, constraints, and failure handling.
5. Add references, examples, templates, scripts, or assets only when they materially help.
6. Link supporting files from `SKILL.md`.
7. Include realistic examples and validate the package.

## Improving a skill

- Preserve compatibility where practical.
- Explain behavior changes that affect existing users.
- Replace vague requests such as "make it professional" with observable criteria.
- Distinguish mandatory requirements from suggestions.
- Never claim a tool or model capability that the host agent may not have.
- Do not include credentials, private user data, or unlicensed assets.

## Pull request checklist

- [ ] Directory name matches frontmatter `name`.
- [ ] Description clearly states purpose and activation context.
- [ ] Instructions are focused, ordered, and actionable.
- [ ] Inputs, outputs, constraints, and failure behavior are explicit.
- [ ] Supporting files are linked and necessary.
- [ ] Examples are realistic.
- [ ] No secrets or unsupported claims are included.
- [ ] Validation passes.
- [ ] Documentation and changelog are updated when relevant.

## Scope

This repository accepts skills and resources directly supporting content creation. General-purpose runtimes, hosted services, orchestration applications, and deployment infrastructure belong in separate projects.
