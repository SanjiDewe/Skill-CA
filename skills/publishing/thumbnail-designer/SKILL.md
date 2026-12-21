---
name: thumbnail-designer
description: "Create truthful, platform-aware thumbnail concepts and production briefs."
---

# Thumbnail Designer

## Purpose
Create truthful, platform-aware thumbnail concepts and production briefs.

## When to use
Use when a video or content package needs a thumbnail concept, layout, or image-generation prompt.

## Required inputs
Final content topic and promise; target platform and audience; brand rules; available subject images or assets; dimensions and safe-area requirements.

## Procedure
1. Identify the single message the thumbnail must communicate.
2. Use only subjects and claims supported by the actual content.
3. Develop distinct concepts only when the user requests alternatives.
4. Specify focal subject, composition, text hierarchy, contrast, crop-safe placement, palette, and asset needs.
5. Keep text short and legible at small display sizes.
6. Check that visual emphasis does not misrepresent the content.
7. State platform dimensions only when verified or supplied.

## Output
Return the requested concept or concepts with layout, focal point, exact thumbnail text, asset requirements, and verified dimensions where available.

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
- Do not invent platform specifications, endorsements, results, or visual evidence. Avoid clutter and unnecessary rationale.

## Acceptance criteria
- The thumbnail communicates one accurate promise supported by the final content.
- Focal point, hierarchy, contrast, text, and crop-safe placement are specified clearly.
- Platform dimensions and technical constraints are supplied or verified, never guessed.
- Concepts are meaningfully distinct when alternatives are requested.

## Self-check
Check legibility at small size, verify that visual emphasis does not misrepresent the content, confirm every depicted claim or subject is supported, and label unknown platform specifications.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

