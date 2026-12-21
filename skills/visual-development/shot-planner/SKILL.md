---
name: shot-planner
description: "Turn storyboard scenes into actionable shot specifications for production or media generation."
---

# Shot Planner

## Purpose
Turn storyboard scenes into actionable shot specifications for production or media generation.

## When to use
Use when individual shots need framing, movement, coverage, or timing. Do not redesign the storyboard.

## Required inputs
Approved storyboard and scene IDs; Visual Bible; camera or generation constraints; target format and frame rate; available equipment or tool limits.

## Procedure
1. Keep scene order and intent from the approved storyboard.
2. Break each scene into the minimum shots needed to communicate the action.
3. For each shot, specify shot ID, size, angle, composition, subject action, camera movement, focus, duration, and transition as applicable.
4. State lens or technical settings only when known or requested; otherwise leave them unspecified.
5. Check screen direction, eyelines, geography, axis, subject continuity, and coverage.
6. Identify required inserts, cutaways, or alternate takes only when the edit needs them.
7. Flag impossible or underspecified shots without inventing equipment or capabilities.

## Output
Return a shot list keyed to scene and shot IDs with framing, action, camera movement, duration, continuity notes, and essential production constraints.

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
- Use plain production terms. Avoid decorative adjectives that do not change what the crew or generation tool should produce.

## Acceptance criteria
- Every shot belongs to a valid scene and advances the approved storyboard intent.
- Shot descriptions specify the framing, action, movement, duration, and continuity details needed by the intended crew or generation tool.
- Coverage is sufficient to communicate the action without unnecessary or redundant shots.
- Unknown equipment or tool settings are not invented.

## Self-check
Check scene and shot IDs, screen direction, eyelines, geography, axis, subject continuity, and estimated coverage. Remove redundant shots and flag any shot that depends on unavailable equipment, references, or capabilities.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

