# Compatibility and Format

## Canonical package format

Skill-CA uses the Agent Skills directory format. Each skill is a directory containing a required `SKILL.md` with YAML frontmatter for `name` and `description`. Optional references, examples, templates, scripts, and assets live alongside it.

The [Agent Skills specification](https://agentskills.io/) is the format authority. Skill-CA does not add provider-specific frontmatter or runtime configuration to its portable core.

## Portability principles

- Write direct, provider-neutral instructions.
- Do not rely on undocumented agent behavior, hidden runtime features, or implicit tool access.
- Keep provider-specific setup in optional documentation, separate from the portable skill.
- Identify required capabilities and explain how to proceed when a host does not expose them.
- Distinguish instructions for preparing an artifact from actual generation, editing, or external execution.
- Do not assume that equivalent models or hosts interpret instructions identically.

## Host responsibilities

The host agent determines how skills are discovered, loaded, invoked, and combined. For a workflow to operate as intended, the host must preserve the relevant instructions, provide required tools, enforce permissions, and retain or pass the necessary context.

Skill-CA describes specialist behavior and handoff expectations; it does not include an orchestration engine. A host that cannot invoke multiple skills or preserve context may still use an individual skill, but must not claim that the full multi-stage workflow ran.

## Compatibility evidence

Use three distinct labels in project notes:
- **Format checked** — package structure and local references passed repository validation.
- **Scenario tested** — named scenarios were run on a named host/model revision, with results recorded.
- **Workflow tested** — a multi-skill sequence and its handoffs were exercised end to end on that host.

Do not describe a host as supported or tested based only on availability or successful file loading. Record host, model, date, package revision, tool access, scenario version, observed limitations, and evaluation evidence.

See [Real-Agent Evaluation Protocol](real-agent-evaluation-protocol.md) for the scenario suite and reporting requirements.
