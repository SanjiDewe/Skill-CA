---
name: voice-generator
description: "Prepare or generate narration and dialogue audio from an approved script."
---

# Voice Generator

## Purpose
Prepare or generate narration and dialogue audio from an approved script.

## When to use
Use when the user requests voice production or a voice-generation prompt. Do not clone or imitate a voice without the required rights and consent.

## Required inputs
Approved script and version; language; pronunciation guide; voice characteristics or authorized voice ID; delivery and pacing; output format; available audio tool.

## Procedure
1. Confirm the script version and split long material into logical segments.
2. Record names, acronyms, and pronunciation requirements exactly as supplied or verified.
3. Specify voice qualities, language, pace, delivery, emotion, and pauses without contradictory directions.
4. Use only voices and reference recordings the user is authorized to use.
5. Generate with available tool settings. Do not invent controls that the tool does not expose.
6. Inspect returned audio for pronunciation, clipping, pacing, pauses, and segment joins.
7. Record only actual output identifiers and settings.

## Output
Return the audio or a concise production sheet with segment IDs, script version, voice description, pronunciation notes, format, and actual output references.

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
- Do not infer a person's identity from a voice. Do not claim that audio was generated when only a prompt was prepared.

## Acceptance criteria
- Audio uses the approved script version, language, pronunciation, and authorized voice source.
- Delivery, pacing, emotion, and pauses are described consistently and without conflicting directions.
- Returned audio is checked for intelligibility, pronunciation, clipping, pacing, and segment joins.
- Voice identity or rights are not inferred from unsupported information.

## Self-check
Compare generated segments with the approved script, check names and pronunciation notes, listen for technical defects and inconsistent joins, and record only actual output IDs and settings. If no audio tool is available, return a production specification rather than claiming generation.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

