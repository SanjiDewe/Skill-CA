---
name: video-generator
description: "Prepare and generate scene-level video clips from approved storyboards and shot specifications."
---

# Video Generator

## Purpose
Prepare and generate scene-level video clips from approved storyboards and shot specifications.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Work one shot or tightly related shot group at a time. Confirm duration, aspect ratio, frame rate, start/end state, subject identity, action, environment, camera movement, lighting, style, and references. Write motion-focused instructions. Use supported image-to-video or reference controls. Inspect results and retry only failed clips.

## Output
Video shot package with shot ID, prompt, references, requested format, provider settings, output record, review result, and continuity notes.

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

## Supporting reference
Use [the shot prompt structure](references/shot-prompt-structure.md) as a prompt-planning checklist, not a guarantee of model behavior.

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
