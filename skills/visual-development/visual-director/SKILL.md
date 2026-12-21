---
name: visual-director
description: "Define a coherent visual identity, art direction, visual bible, reference strategy, and continuity rules before media generation."
---

# Visual Director

## Purpose
Define a coherent visual identity, art direction, visual bible, reference strategy, and continuity rules before media generation.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Translate the approved brief and script into a visual system: medium/style, palette, lighting, composition, camera language, texture, environment, character, wardrobe, props, period accuracy, aspect ratio, and continuity invariants. Separate fixed requirements from flexible choices. Identify reference assets needed.

## Output
A Visual Bible with style statement, palette, lighting, camera rules, character/environment/prop references, continuity constraints, exclusions, and approval notes.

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
Use [the Visual Bible template](templates/visual-bible-template.md) to record approved visual rules and references.

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
