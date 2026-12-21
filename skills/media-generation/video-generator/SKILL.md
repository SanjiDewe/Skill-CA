---
name: video-generator
description: "Prepare or generate video clips from approved storyboards and shot specifications."
---

# Video Generator

## Purpose
Prepare or generate video clips from approved storyboards and shot specifications.

## When to use
Use when the user requests a video clip or a video-generation prompt. Do not claim a clip exists unless the host tool returns it.

## Required inputs
Approved storyboard and shot IDs; Visual Bible; clip duration; aspect ratio and frame rate; start/end references; available video-generation tool and limits.

## Procedure
1. Confirm whether the deliverable is a prompt, generated clip, or both.
2. Work at shot level unless the tool requires another unit.
3. Specify subject identity, action, environment, camera movement, lighting, style, duration, and start/end state.
4. Use references and continuity constraints from approved upstream material.
5. Describe motion and temporal changes explicitly. Avoid contradictory actions or excessive simultaneous movement.
6. Use only parameters supported by the available tool. Do not invent provider-specific settings.
7. Inspect returned clips for identity, motion, continuity, and requested duration. Retry only when authorized and useful.

## Output
For prompt-only work, return the shot prompt and required settings. For generation, return actual clips or returned asset references with a short status. List unresolved failures only.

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
- The shot prompt structure is a planning aid, not a guarantee of model output. Never invent clip URLs, file paths, or generation status.

## Acceptance criteria
- Each prompt or clip maps to approved scene and shot requirements.
- Subject identity, action, temporal progression, camera behavior, and start/end states are clear.
- Tool parameters are limited to documented or exposed controls.
- Returned clips are inspected for motion, continuity, duration, and brief alignment.

## Self-check
Check every returned clip against its shot specification, note temporal artifacts or continuity breaks, and verify duration and asset references from tool output. Distinguish a prompt, a failed attempt, and a generated clip.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

