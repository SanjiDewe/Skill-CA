---
name: voice-generator
description: "Produce narration, dialogue, or localized speech audio from an approved script."
---

# Voice Generator

## Purpose
Produce narration, dialogue, or localized speech audio from an approved script.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Confirm script version, language, pronunciation, voice characteristics, delivery, pacing, emotion, and usage rights. Segment long narration at natural boundaries. Keep settings consistent. Inspect pronunciation, pacing, clipping, pauses, and joins. Record corrections.

## Output
Voice production sheet and audio manifest with segment IDs, voice description/ID, settings, pronunciation notes, file details, and review status.

## Quality checklist
- The result addresses the requested task and audience.
- Inputs, assumptions, and unresolved issues are explicit.
- Outputs are specific enough for another agent or human to use.
- Claims, references, and asset provenance are not fabricated.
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
