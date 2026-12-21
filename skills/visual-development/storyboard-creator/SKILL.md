---
name: storyboard-creator
description: "Translate an approved script into a sequential scene-by-scene visual plan before filming or generation."
---

# Storyboard Creator

## Purpose
Translate an approved script into a sequential scene-by-scene visual plan before filming or generation.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Read the locked script and Visual Bible. Split into scenes by visual beat. Define each scene's purpose, script coverage, location, subjects, action, composition, camera, lighting, duration, transition, audio, references, and continuity dependencies. Check runtime and narrative coverage.

## Output
A storyboard with unique scene IDs, time ranges, visual description, shot intent, camera direction, audio notes, references, continuity links, and approval status.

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
Use [the storyboard template](templates/storyboard-template.md) to structure scene-level plans.

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
