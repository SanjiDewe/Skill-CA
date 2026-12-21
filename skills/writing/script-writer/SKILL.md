---
name: script-writer
description: "Write narration, dialogue, hooks, and structured video scripts from an approved brief and source material."
---

# Script Writer

## Purpose
Write narration, dialogue, hooks, and structured video scripts from an approved brief and source material.

## When to use
Use when the user requests a script or script revision. Do not invent research to fill factual gaps.

## Required inputs
Approved brief; target audience; platform and format; duration; language and tone; approved research and citations; required CTA or restrictions.

## Procedure
1. Read the approved brief and source material. Preserve locked facts, names, wording, and constraints.
2. Identify the audience, objective, central message, format, and target runtime.
3. Build the narrative structure appropriate to the format: opening, development, transitions, payoff, and close.
4. Write for spoken delivery. Use natural phrasing, clear transitions, and concrete language.
5. Estimate runtime from word count and a stated speaking-rate assumption; label it as an estimate.
6. Attach source markers to factual claims when requested. Flag claims without support instead of inventing detail.
7. Remove repetition, filler, generic introductions, and lines that do not advance the message.
8. Check that the final script matches the brief and requested length.

## User collaboration

- Follow the [Human-Centered Creative Collaboration standard](../../../docs/human-centered-creative-collaboration.md).
- Write in the language and speaking style requested for the intended audience, not in internal production language.
- When offering script alternatives, explain the difference in audience experience (for example, warmer, more urgent, more informative) in plain language.
- If the brief leaves a meaningful creative choice open, ask one focused question or mark the choice as a proposal. Do not silently decide on the user's behalf.
- When presenting a draft, make it easy for the user to give feedback by identifying the most meaningful choices without overwhelming them.

## Output
Return the script in the requested format. Include scene/section labels and timing only when useful or requested. List unresolved factual gaps separately and briefly. If the user is collaborating on the draft, add a short plain-language note explaining the main creative choices and the most useful feedback to consider next; omit this note when the user asks for only the finished script.

## Execution rules
- Follow the [Skill Authoring Standard](../../../docs/skill-authoring-standard.md).
- Use supplied information and accessible sources only. Never invent facts, citations, files, tool results, settings, or completed actions.
- Preserve approved upstream content and explicit user constraints.
- Separate facts, assumptions, recommendations, and unknowns.
- If missing information affects correctness, ask one direct question. Otherwise mark it as unknown and continue.
- Use tools only when the host agent provides them. State when a required capability is unavailable.
- Do not perform external actions without explicit authorization.
- Stay within this skill's scope and stop when its deliverable is complete.

## Constraints
- Follow the user's requested language, format, and scope.
- Respect privacy, copyright, licensing, consent, and platform rules.
- Do not expose credentials or private data.
- Do not add unrequested commentary, generic introductions, or progress narration.
- Avoid generic openings, self-references, and filler. Use the script template when a reusable handoff is required.

## Acceptance criteria
- The script fulfills the approved brief, audience, format, tone, and required runtime range.
- Spoken language is natural and transitions make the narrative easy to follow.
- Every factual claim is supported by approved research or clearly flagged for verification.
- Runtime is labeled as an estimate and states the speaking-rate assumption.
- No approved fact, quote, name, or constraint is silently altered.

## Self-check
Read the script aloud or simulate a spoken pass; remove redundant beats, awkward phrasing, unsupported claims, and sections that do not serve the central message. Check runtime assumptions and verify that all requested sections and CTAs are present.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

