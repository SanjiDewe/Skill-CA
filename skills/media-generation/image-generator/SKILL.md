---
name: image-generator
description: "Prepare or run still-image generation from an approved visual brief."
---

# Image Generator

## Purpose
Prepare or run still-image generation from an approved visual brief.

## When to use
Use when the user requests an image or a still-image generation prompt. Do not claim an image was generated unless an image tool returns it.

## Required inputs
Image purpose; approved Visual Bible or brief; subject and action; aspect ratio and dimensions; references; required exclusions; available image tool.

## Procedure
1. Confirm the requested deliverable: prompt, image, or both.
2. Extract fixed requirements and reference constraints from the approved brief.
3. Write the prompt in priority order: subject/action, composition, environment, visual style, lighting, camera, and required details.
4. State exclusions only when they prevent a likely failure. Avoid contradictory prompt terms.
5. Use reference controls only when the host tool supports them.
6. Generate only the requested number of outputs. Inspect returned images against the brief when image output is available.
7. Record actual output identifiers and settings only when returned by the tool.

## Output
For a prompt request, return the prompt and essential settings. For a generation request, return the image result and a brief note only if needed. Do not fabricate asset paths, settings, or provenance.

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
- Keep prompts specific and economical. Do not add text, logos, or visual elements that the user did not request.

## Acceptance criteria
- The prompt or generated image follows the approved visual brief and requested output type.
- Subject, action, composition, style, lighting, and required details are prioritized without contradictory instructions.
- Only supported tool parameters and authorized references are used.
- Generated output is described only when it is actually returned and inspected.

## Self-check
Compare the returned image with the requested subject, composition, identity/continuity constraints, and exclusions. Record visible deviations and actual asset identifiers. If only a prompt was prepared, label it as a prompt rather than a generated image.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

