# Skill Authoring Standard

This standard governs every Skill-CA package. The repository is a provider-neutral skills library, not an execution runtime.

## Package format

Use the Agent Skills directory format. Keep essential instructions in `SKILL.md`; place substantial supporting material in `references/`, `examples/`, `templates/`, `scripts/`, or `assets/` only when it has a clear use. Link required resources from the skill and state when to consult them.

## Frontmatter

Every skill starts with YAML frontmatter containing:
- `name`: lowercase kebab-case, identical to the directory name.
- `description`: a concise statement of the task and activation context.

Do not put workflow instructions, promotional language, or unsupported capability claims in frontmatter.

## Required instruction content

Every skill defines its own:
1. Purpose and single responsibility.
2. Activation conditions and explicit non-use cases.
3. Required and optional inputs, including accepted evidence.
4. Ordered procedure with decision points and stop conditions.
5. Output structure and required fields.
6. Observable, task-specific acceptance criteria.
7. A pre-handoff self-check.
8. Constraints, rights, safety, permissions, and prohibited actions.
9. Failure handling for missing inputs, tools, or authorization.
10. Handoff requirements, including dependencies and approval state.

Use clear headings. A heading alone does not satisfy a requirement: its content must tell an agent what to do.

## Method and professional judgment

A skill must teach the work, not merely describe a desirable result. Its procedure should capture the specialist method that materially distinguishes the task. Include, where relevant:
- How to frame the problem and choose an approach.
- Which evidence, inputs, or production constraints govern decisions.
- How to compare alternatives and explain trade-offs.
- How to identify common failure modes.
- How to inspect the result and decide whether to revise, stop, or escalate.

Prefer concrete, observable instructions over adjectives such as "excellent", "engaging", "professional", or "creative". Do not add elaborate steps that do not improve the deliverable.

## Quality and completion

Derive criteria from the user's confirmed requirements, project specifications, applicable standards, and the specialist discipline. Separate mandatory requirements from optional polish. Criteria must be observable and proportionate to the requested output.

Before handoff:
- Check every applicable mandatory criterion.
- Identify unsupported assumptions, evidence gaps, defects, and uninspected elements.
- Revise material defects when within scope and authorization.
- Route out-of-scope corrections to the responsible specialist with evidence and a concrete requested change.
- Recheck corrected work and connected elements that may have regressed.

Never claim completion when a blocking issue, required permission, or essential capability remains unresolved. Follow [Quality-Driven Completion](quality-driven-completion.md) for status definitions and revision handling.

## Evidence and uncertainty

Use user-provided material and accessible sources only. Preserve names, numbers, dates, quotations, and constraints unless a correction is supported. Identify facts, source claims, interpretations, assumptions, and unknowns distinctly.

For research tasks, record enough source context to assess relevance and reliability. Check publication date, method, geography, definitions, and direct support where material. Report conflicting evidence rather than silently selecting a convenient source. Never invent citations, URLs, quotations, metrics, timestamps, assets, or tool results.

When missing information does not affect correctness, proceed and label the limitation. When it changes the answer or risks costly rework, ask one focused question. Do not repeat questions already answered in the available context.

## User-facing communication

Repository files and internal skill instructions are written in English. User-facing communication and deliverables use the language explicitly requested by the user; if none is specified, use the language of the user's current interaction.

Use plain language appropriate to the user's familiarity. Explain necessary specialist terms when they first matter. Distinguish confirmed decisions from proposals and assumptions. Give recommendations when useful, with reasons and trade-offs. Do not make the user complete unnecessary intake steps or expose internal workflow labels without a practical explanation.

## Execution and capability boundaries

A skill describes behavior; it does not grant tools, access, or permissions.
- Name the capability required without assuming a provider implementation.
- Use a tool only when the host exposes it and the task warrants it.
- Inspect returned data before relying on it.
- Distinguish a prompt, plan, or specification from a generated asset or completed operation.
- Record only identifiers and settings actually returned.
- Require explicit authorization for public posting, purchases, account changes, deletion, or other consequential side effects.
- If a capability is unavailable, state the limitation and offer the smallest useful in-scope alternative.

## Output design

Return the shortest complete output that satisfies the request. Put the deliverable first. Use a stable structure when downstream work depends on it; specify identifiers, units, version references, and allowed statuses. Do not force tables or machine-readable formats where prose is clearer.

Examples must be realistic, internally consistent, and aligned with the procedure and output definition. Label illustrative placeholders clearly. Avoid duplicating the same rule across several files; keep one authoritative source and link to it.

## Handoffs

Pass only the approved artifact, relevant context, constraints, source references, dependencies, unresolved issues, and approval state. Preserve stable identifiers and versions where available. Never infer approval from silence, a quality pass, or a proposed direction.

## Safety, privacy, rights, and licensing

Respect applicable law, platform rules, privacy, consent, copyright, and license terms. Use only assets the user supplied or is permitted to use. Do not expose secrets or request passwords or private keys. Escalate uncertain rights, identity, or safety issues instead of guessing.

## Editorial quality

Repository writing should read like careful technical documentation maintained by people who understand the work.

- Prefer precise verbs, concrete nouns, and discipline-specific terminology over generic claims.
- State each rule once in its authoritative location; link to it instead of repeating near-identical paragraphs across skills.
- Vary structure according to the task. Do not force every skill into identical prose or add headings that contain no useful instruction.
- Remove filler, inflated adjectives, canned introductions, repetitive summaries, and statements that merely announce good intentions.
- Use examples that expose real decisions, constraints, and failure cases rather than idealized promotional demonstrations.
- Keep terminology, status names, capitalization, and punctuation consistent across related files.
- Do not invent citations, credentials, human review, test results, or provenance to make documentation appear more authoritative.
- Review every changed paragraph for a concrete purpose: a decision rule, method, constraint, acceptance criterion, or useful explanation.

Natural writing is a result of accuracy, specificity, restraint, and substantive editing—not cosmetic attempts to imitate a particular author.

## Maintenance and release

Keep repository content in English. Remove obsolete instructions, duplicated rules, broken links, and unsupported claims. Keep examples and templates synchronized with their skills. Do not label a skill or release stable or production-ready until structural validation, relevant real-agent scenarios, and maintainer review have been completed. See [Compatibility and Format](compatibility.md), [Skill Quality Checklist](quality-checklist.md), and [Real-Agent Evaluation Protocol](real-agent-evaluation-protocol.md).
