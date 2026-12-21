---
name: shot-planner
description: "Turn storyboard panels into actionable shot specifications including framing, camera movement, coverage, and timing."
---

# Shot Planner

## Purpose
Turn storyboard panels into actionable shot specifications including framing, camera movement, coverage, and timing.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Specify shot size, angle, lens/look where relevant, camera and subject movement, composition, focus, duration, transition, coverage, and production constraints. Maintain screen direction and spatial continuity. Identify shots needing inserts or alternate takes.

## Output
A shot list keyed to scene and shot IDs with framing, movement, action, duration, transition, references, and production notes.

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

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
