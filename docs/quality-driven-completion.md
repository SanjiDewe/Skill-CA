# Quality-Driven Completion

## Purpose

Define when a Skill-CA task is ready to hand back to the user. Completion means more than producing an output: the result must satisfy the user's approved direction, meet the relevant professional requirements, and survive a meaningful quality review.

This standard applies across the content lifecycle. The checks must be adapted to the deliverable; they are not a universal scorecard.

## Definition of done

A deliverable is ready for user review only when all applicable conditions are true:

1. **Intent alignment** — it addresses the user's actual objective and follows the latest user-confirmed brief.
2. **Requirement coverage** — required content, format, scope, constraints, and delivery specifications are satisfied.
3. **Domain quality** — it meets the relevant standards of the specialist task, such as narrative clarity, research reliability, visual continuity, audio intelligibility, or technical correctness.
4. **Consistency** — there are no unresolved contradictions across the brief, research, script, visual plan, assets, and final output.
5. **Evidence integrity** — factual claims, citations, source references, generated assets, and completed actions are genuine and traceable where required.
6. **Usability** — the deliverable is complete enough for its intended next use, with dependencies and limitations made clear.
7. **Approval integrity** — proposals are not represented as user decisions, and user approval is not inferred from silence.

A criterion that cannot be inspected must be marked **Not reviewed** or **Blocked**, not passed.

## Quality criteria

Before execution, identify the criteria that matter for the requested deliverable. Derive them from, in order:

1. Explicit user requirements and the approved creative brief.
2. Relevant project specifications and accepted references.
3. The specialist skill's domain standards.
4. Applicable factual, legal, rights, accessibility, and platform requirements.

Keep objective requirements separate from subjective preferences. A subjective preference becomes a review criterion when the user confirms it. Do not invent a numeric quality score or claim that a subjective choice is objectively superior.

## Improvement cycle

Use this cycle when review finds a material gap:

1. **Produce** — the responsible specialist creates the requested deliverable.
2. **Self-check** — that specialist checks its output against its task-specific acceptance criteria before handoff.
3. **Review** — Quality Controller inspects the deliverable against the approved brief and applicable criteria.
4. **Diagnose** — record each issue with severity, evidence, affected component, and a concrete correction.
5. **Route** — send each correction to the skill responsible for the affected work. Preserve approved upstream decisions.
6. **Revise** — the responsible specialist changes only what is needed, unless the user approves a wider change.
7. **Re-review** — inspect every corrected issue and run relevant regression checks for connected work.
8. **Close or escalate** — close only when all blocking and major issues are resolved or explicitly accepted by the user. Escalate unresolved conflicts, missing capabilities, or repeated failures with clear options.

Do not repeat the cycle mechanically when no meaningful improvement is possible. If a correction depends on a user decision, missing source, unavailable tool, or external permission, pause and identify that dependency.

## Issue severity

- **Critical** — creates a safety, rights, privacy, or serious factual-integrity problem; stop the affected work.
- **Blocking** — prevents the deliverable from meeting its core objective or an explicit requirement; must be resolved before handoff as complete.
- **Major** — materially weakens quality, consistency, or usability; resolve before handoff unless the user explicitly accepts the limitation.
- **Minor** — a localized polish opportunity that does not materially affect the objective; fix when proportionate or list as a recommendation.

Severity must be justified by evidence and impact, not by personal taste.

## User alignment and approval

- The user's latest confirmed direction remains authoritative.
- Do not silently change the objective, audience, message, tone, format, or approved references to improve an agent's preferred version.
- When a proposed improvement changes a confirmed creative decision, explain the trade-off and ask for approval before applying it.
- Preserve feedback and approval status across handoffs.
- A quality review is not user approval. The user retains final acceptance of subjective creative work.
- Public publishing, account actions, purchases, and other consequential external actions require explicit authorization even when the content has passed QA.

## Handoff record

For work that passes through multiple skills, pass a concise record containing:

- Project and deliverable identifier.
- Current brief version or reference.
- Responsible skill and completed work.
- Acceptance criteria and review status.
- Resolved issues and remaining issues.
- Sources, assets, dependencies, and tool limitations.
- User decisions still required.
- Approval state: **Proposed**, **In review**, **Ready for user review**, **User approved**, or **Blocked**.

Use only statuses supported by the actual work. "Ready for user review" does not mean "User approved."

## User experience and communication

Quality includes how the user is guided through the work, not only the quality of the final artifact.

- Explain progress, findings, trade-offs, and required decisions in plain language appropriate to the user.
- Do not expose raw severity codes, internal routing labels, or specialist jargon without explaining what they mean in practical terms.
- When requesting a decision, explain why it matters and what changes under each meaningful option.
- When giving criticism, identify the specific issue, why it affects the user's goal, and a practical way to improve it.
- Preserve the user's creative ownership. A technically stronger alternative is still a proposal if it changes an approved direction.
- Do not force the user through every production stage when their request needs only one stage.

Follow [Human-Centered Creative Collaboration](human-centered-creative-collaboration.md) for the full communication standard.

## Runtime boundary

Skill-CA is a skills library, not an orchestration runtime. These instructions describe the behavior an agent host should coordinate. A host that cannot invoke skills, preserve handoff context, inspect deliverables, or run revision cycles cannot claim that the full quality-driven workflow was completed.