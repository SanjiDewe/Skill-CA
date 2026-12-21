---
name: image-generator
description: "Prepare and execute controlled still-image generation from an approved visual brief or storyboard."
---

# Image Generator

## Purpose
Prepare and execute controlled still-image generation from an approved visual brief or storyboard.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Confirm the image's purpose and references. Specify subject/action, composition, environment, style, lighting, camera, aspect ratio, and exclusions. Use reference-image controls when available. Generate only necessary variants, inspect results against the brief, and record the selected asset and settings.

## Output
Image prompt package and asset record: purpose, prompt, references, provider/model if used, dimensions, settings, output location, provenance, and review status.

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
