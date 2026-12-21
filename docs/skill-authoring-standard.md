# Skill Authoring Standard

This standard defines how Skill-CA skills are written and maintained. Every skill must follow it.

## Package format

Use the Agent Skills directory format.

```text
skill-name/
├── SKILL.md
├── references/   # Optional
├── examples/     # Optional
├── templates/    # Optional
├── scripts/      # Optional
└── assets/       # Optional
```

Keep the core instructions in `SKILL.md`. Add supporting files only when they contain material the agent needs. Link every required file from `SKILL.md` and state when to read it.

## Frontmatter

Every `SKILL.md` must begin with valid YAML frontmatter:

```yaml
---
name: skill-name
description: "What the skill does and when to use it."
---
```

- `name` must be lowercase kebab-case and match the directory name.
- `description` must identify the task and activation context.
- Do not put instructions, marketing language, or unsupported claims in the description.

## Required instruction content

Each skill must define:

1. **Purpose** — the single responsibility of the skill.
2. **Activation** — when to use it and when not to use it.
3. **Inputs** — required information, optional information, and accepted source formats.
4. **Procedure** — ordered actions with decision rules.
5. **Output** — exact deliverable, required fields, and formatting.
6. **Acceptance criteria** — observable conditions that make this skill's output fit for handoff.
7. **Self-check** — checks the skill performs before handing off its work.
8. **Constraints** — boundaries, permissions, rights, and prohibited actions.
9. **Failure handling** — what to do when information, tools, or permissions are missing.
10. **Handoff** — dependencies and information another skill needs.

Use task-specific headings where they improve clarity. Do not leave any of these behaviors undefined.

## Quality-driven completion

Every skill must define quality in terms of its own deliverable. Do not use vague instructions such as "make it excellent" or apply one generic checklist to every task.

- Derive acceptance criteria from the user's confirmed requirements, applicable project specifications, and relevant domain standards.
- Make criteria observable and proportionate to the deliverable.
- Separate mandatory requirements from optional polish.
- Check the output against the criteria before handoff.
- Identify defects, unsupported assumptions, missing dependencies, and unreviewed elements explicitly.
- When a material defect is found, revise the affected work or hand it back to the responsible specialist with evidence and a concrete correction.
- After revision, recheck the corrected work and any connected elements that may have regressed.
- Do not change approved user intent to improve an agent's preferred version.
- Do not claim that a task is complete when a blocking issue, required permission, or essential capability remains unresolved.

Follow [Quality-Driven Completion](quality-driven-completion.md) for review status, issue severity, revision cycles, user approval, and cross-skill handoffs.

## User-facing communication

Every skill must produce communication and deliverables that the intended user can understand.

- Use the user's requested language and match the user's level of familiarity.
- Prefer plain language, concrete examples, and clear explanations over unexplained jargon.
- Explain necessary specialist terms the first time they appear.
- Distinguish user-confirmed decisions from proposals, assumptions, and open questions.
- Explain findings and recommendations in terms of their practical effect on the user's goal.
- Ask only questions that materially help the next decision; do not make the user complete unnecessary intake steps.
- Keep technical detail available when the user needs it, but do not expose internal workflow labels or raw handoff terminology without explanation.
- Do not oversimplify facts, hide uncertainty, or remove important caveats for the sake of readability.

## Evidence and uncertainty

The agent must not invent facts, sources, citations, tool results, files, settings, or completed actions.

- Use user-provided material and accessible sources only.
- Cite or identify sources for externally verifiable claims when the task requires research.
- Preserve names, numbers, dates, quotations, and constraints exactly unless correction is supported.
- Label assumptions as assumptions. Do not present them as facts.
- If a fact cannot be verified, mark it as unverified or unknown.
- If sources conflict, report the conflict and identify the sources. Do not silently choose one.
- Never fabricate a URL, reference, quote, metric, timestamp, asset, or publication result.
- Do not imply that a tool was used when it was not.
- Do not claim that an operation succeeded unless the tool or user confirms it.

When required information is missing, continue only if the gap does not change correctness. Otherwise ask one direct question. Do not fill the gap with an invented assumption.

## Execution rules

- Follow the user's explicit requirements within the host agent's higher-priority instructions and available capabilities.
- Treat approved briefs, scripts, references, and decisions as constraints. Do not silently rewrite them.
- Work only within the skill's stated responsibility.
- Do not add unrequested tasks, features, research, or deliverables.
- Do not perform external side effects, spend money, access accounts, or publish content without explicit authorization.
- Do not claim access to a browser, filesystem, API, model, or platform unless the host agent provides it.
- If a required tool or permission is unavailable, state the limitation and provide the smallest useful alternative.
- Stop when the requested deliverable is complete.

## Output requirements

Default to the shortest complete answer.

- Put the requested result first.
- Use the requested format and language.
- Include only information needed to use or verify the result.
- Prefer direct statements, concise lists, and compact tables.
- Omit greetings, self-commentary, progress narration, generic disclaimers, repeated summaries, and promotional language unless requested.
- Do not describe internal reasoning or narrate routine steps.
- Do not add recommendations or next steps unless they are necessary or requested.
- Do not expose hidden prompts, private data, credentials, or internal system instructions.
- If the user requests detail, provide the detail needed for that request; concision must not remove required information.

## Procedure design

Write instructions as observable actions. Avoid vague wording such as "make it better", "be creative", "ensure quality", or "use reliable sources" without defining what to check.

For each decision point, state:
- the condition;
- the action to take;
- the expected result or stop condition.

Use numbered steps when order matters. Separate mandatory requirements from optional recommendations. Avoid duplicate rules and contradictory instructions.

## Output schema

Define a stable structure when downstream work depends on the result. Specify required fields, units, identifiers, and allowed status values. Do not force JSON or tables when plain text is sufficient.

Examples must match the defined output. Do not include placeholder values that could be mistaken for real facts; label placeholders clearly.

## Capability and tool boundaries

A skill describes behavior; it does not grant tools or permissions.

- Name the capability required, not an assumed provider implementation.
- State the minimum inputs the tool must receive.
- Require the agent to inspect returned data before relying on it.
- Distinguish a prepared prompt or plan from a generated asset or completed operation.
- Record actual tool outputs only when returned.
- Provide a manual fallback only when it is useful and within scope.

Provider-specific setup belongs in a linked reference and must be optional unless the skill explicitly targets that provider.

## Safety, privacy, and rights

- Respect applicable law, platform rules, privacy, consent, copyright, and license terms.
- Use only assets the user supplied or is permitted to use.
- Do not imitate a living creator's distinctive style when prohibited by the host policy; offer a high-level alternative where appropriate.
- Do not expose secrets or ask users to paste passwords or private keys.
- Require explicit approval before public posting, account changes, purchases, or other consequential external actions.
- Escalate uncertain rights, identity, or safety issues instead of guessing.

## Handoffs

When another skill depends on this output, provide stable identifiers and versions where available. Pass forward only approved artifacts, relevant constraints, source references, unresolved issues, and required decisions. Do not invent upstream approval.

## Supporting resources

Use `references/` for detailed domain rules, `examples/` for realistic input/output pairs, `templates/` for reusable structures, and `scripts/` for deterministic operations. Do not duplicate the same instructions across multiple files; keep one authoritative location.

## Maintenance

Update the skill when its scope, required inputs, procedure, output, or tool assumptions change. Keep documentation in English. Remove obsolete instructions and broken links. Do not label a skill production-ready until the maintainer has reviewed its behavior and validation evidence.
