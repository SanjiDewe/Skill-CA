---
name: audio-designer
description: "Plan music, ambience, and sound effects for an approved audio or video production."
---

# Audio Designer

## Purpose
Plan music, ambience, and sound effects for an approved audio or video production.

## When to use
Use when a project needs an audio cue plan or sound-generation brief. Do not create or source unlicensed audio.

## Required inputs
Approved script/storyboard; scene IDs and timing; mood and brand constraints; dialogue priorities; delivery format; available licensed or original audio sources.

## Procedure
1. Map audio needs to the approved scene order and timing.
2. Classify each cue as music, ambience, sound effect, silence, or transition.
3. Specify purpose, mood, duration, entry/exit, intensity, and dialogue-mix relationship.
4. Use licensed, user-provided, or original material. Record source and license where available.
5. Avoid cues that obscure speech or conflict with the visual action.
6. Specify mix and delivery requirements only when known or requested.
7. Flag missing rights or unavailable source material.

## Output
Return an audio cue sheet with scene/timecode, cue type, purpose, duration, mix notes, source/license, and unresolved rights or asset needs.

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
- Do not invent track titles, license terms, or source URLs. A cue plan is not a generated or licensed audio asset.

## Acceptance criteria
- Every cue is tied to an approved scene, timing, and narrative or emotional purpose.
- Music, ambience, effects, silence, and transitions are distinguished.
- Dialogue intelligibility and mix priority are considered.
- Source, license, and rights gaps are visible; no asset is represented as cleared without evidence.

## Self-check
Check cue timing against scene order, look for masking or contradictory cues, verify that every named source and license is supported, and identify any rights or asset dependency that prevents use.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

