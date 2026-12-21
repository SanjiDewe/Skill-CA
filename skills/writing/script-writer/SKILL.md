---
name: script-writer
description: "Turn an approved brief and research into a narration script, dialogue, hook, or structured long-form and short-form video script."
---

# Script Writer

## Purpose
Turn an approved brief and research into a narration script, dialogue, hook, or structured long-form and short-form video script.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Confirm audience, platform, duration, tone, and approved sources. Build a narrative arc with hook, setup, sections, transitions, payoff, and close. Write for spoken delivery. Estimate runtime using word count and speaking pace. Add scene IDs, timing, visual/audio cues, and source markers when requested. Review pacing, repetition, clarity, and factual drift.

## Output
A versioned master script with sections/scenes, narration/dialogue, timing estimates, visual/audio cues, source references, and unresolved facts.

## Quality checklist
- The result addresses the requested task and audience.
- Inputs, assumptions, and unresolved issues are explicit.
- Outputs are specific enough for another agent or human to use.
- Claims and references are not fabricated.
- Approved upstream decisions are preserved.

## Constraints and safety
- Follow the user's brief and applicable platform rules.
- Respect copyright, licensing, privacy, and attribution.
- Do not expose credentials or request passwords.
- Do not perform external side effects without explicit authorization.
- If a required capability is unavailable, explain the limitation and provide a supported fallback.

## Failure handling
Ask only for missing details that materially affect correctness. Preserve completed work when a tool fails. Never invent a successful result.

## Supporting template
Use [the master script template](templates/script-template.md) when a consistent script hand-off is needed.

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
