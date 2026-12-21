# Skill Authoring Standard

Skill-CA uses the Agent Skills directory format as its canonical package format.

## Required package shape

```text
skill-name/
├── SKILL.md              # Required
├── references/           # Optional detailed knowledge
├── examples/             # Optional worked examples
├── templates/            # Optional reusable output structures
├── scripts/              # Optional deterministic helpers
└── assets/               # Optional static assets
```

Do not create empty support directories simply for uniformity. Add resources only when they improve execution.

## Required frontmatter

```yaml
---
name: skill-name
description: A concise explanation of what the skill does and when an agent should use it.
---
```

- `name` must be lowercase, use numbers and hyphens only, and match the skill directory name.
- `description` must explain both purpose and activation context.
- Keep frontmatter valid YAML.
- Optional metadata may be added only when supported by the target host and documented.

## Recommended instruction sections

1. Purpose
2. When to use
3. Required inputs
4. Procedure
5. Output format
6. Quality checklist
7. Constraints and safety
8. Failure handling
9. Related skills
10. References

Headings may vary, but instructions must be actionable and complete.

## Progressive disclosure

Keep `SKILL.md` focused. Move detailed domain knowledge, long checklists, provider notes, and large examples into supporting files. Link each supporting file explicitly and explain when to read it.

## Portability

- Describe required capabilities, not assumed vendor APIs.
- Make provider-specific instructions optional and clearly labeled.
- Do not assume filesystem, browser, shell, or publishing access unless the host agent supplies it.
- State what to do when a required capability is unavailable.

## Output discipline

Define usable output structures. Prefer Markdown or JSON examples where consistency matters. Do not require proprietary schemas unless they are explained and an example is provided.

## Safety and rights

Do not request secrets in plain text, bypass platform controls, or silently publish content. Require human review for consequential factual, rights-sensitive, paid, account, and public publishing actions.
