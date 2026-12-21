# Compatibility and Format

## Canonical format

Skill-CA uses the Agent Skills directory format:

- Each skill is a directory containing a required `SKILL.md`.
- `SKILL.md` starts with YAML frontmatter containing `name` and `description`.
- Optional references, examples, templates, scripts, and assets are stored inside the skill directory.

See the [Agent Skills specification](https://agentskills.io/) for the format definition.

## Compatibility policy

The Agent Skills format is the source of truth. Do not add provider-specific frontmatter or runtime configuration to the portable core unless the format explicitly supports it.

A host agent may support only part of a package. Each skill must identify required tools and optional resources, and explain what to do when they are unavailable. A skill must not claim that it can access a service, file, account, model, or external system by itself.

## Instruction portability

- Use direct, provider-neutral instructions.
- Avoid references to undocumented agent behavior or hidden runtime features.
- Keep provider-specific setup in optional references.
- Do not rely on a tool unless the host agent exposes it.
- Distinguish a prompt, plan, or specification from an executed operation or generated asset.
- Do not assume that one agent's interpretation guarantees identical behavior in another.

## Required host behavior

For a skill to work as intended, the host agent must preserve the skill instructions, provide any required tools, and respect its permission boundaries. If the host cannot meet a requirement, the agent must state the limitation rather than simulate the missing capability.

Compatibility claims must be based on actual checks. Listing a platform as a possible host does not mean the skill has been tested there.
