# Compatibility and Format

## Canonical format

Skill-CA follows the open Agent Skills directory convention:
- A skill is a directory.
- Each skill contains a required `SKILL.md`.
- The file begins with YAML frontmatter containing `name` and `description`.
- Optional references, examples, templates, scripts, and assets live alongside the skill.

See [Agent Skills](https://agentskills.io/) for the format specification and ecosystem guidance.

## Hybrid distribution

The portable core is the skill package. Supporting resources are optional extensions:
- `references/`: detailed knowledge loaded when needed.
- `examples/`: realistic worked examples.
- `templates/`: reusable output skeletons.
- `scripts/`: deterministic helper utilities.
- `assets/`: static files used by the skill.

A host agent may support only part of this layout. The `SKILL.md` must explain optional dependencies and provide a useful fallback where possible.

## Provider neutrality

A skill may request a capability such as web search or video generation, but cannot create that capability by itself. The host agent must provide an appropriate tool, connector, API, or user-supplied material.

Provider-specific notes should live in references and must not make core instructions unusable with other providers.
