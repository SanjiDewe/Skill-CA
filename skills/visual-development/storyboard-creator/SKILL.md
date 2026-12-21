---
name: storyboard-creator
description: "Convert an approved script into a sequential scene-by-scene visual plan."
---

# Storyboard Creator

## Purpose
Convert an approved script into a sequential scene-by-scene visual plan.

## When to use
Use when a script needs visual planning before filming, animation, or generation. Do not rewrite the script unless asked.

## Required inputs
Approved script and version; Visual Bible if available; target duration and aspect ratio; production limits; supplied references.

## Procedure
1. Use the approved script as the source of dialogue and narrative order.
2. Split the script into scenes at changes of location, time, action, or visual beat.
3. Assign stable scene IDs and map each scene to the exact script passage it covers.
4. Specify subject, action, location, composition, shot intent, camera, lighting, duration, audio, and transition where relevant.
5. Carry forward Visual Bible continuity rules. Mark missing visual information instead of inventing canon.
6. Check that every script passage is represented and scene durations fit the target runtime.
7. Flag production dependencies and unresolved decisions.

## Output
Return a numbered storyboard or table with scene ID, script coverage, visual action, shot intent, duration, audio/transition notes, references, and open issues. Keep descriptions production-ready and concise.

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
- Do not add scenes that change the story or imply unapproved events. Use the storyboard template for multi-scene handoffs.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

