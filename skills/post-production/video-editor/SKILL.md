---
name: video-editor
description: "Plan or execute an edit using approved video, audio, graphics, and subtitle assets."
---

# Video Editor

## Purpose
Plan or execute an edit using approved video, audio, graphics, and subtitle assets.

## When to use
Use when the user requests an edit plan, timeline, or video edit. Do not claim to modify media unless an editing tool actually performs the operation.

## Required inputs
Approved script and storyboard; asset manifest; source media; target runtime, aspect ratio, frame rate, and codec; subtitle and graphics requirements; available editing tool.

## Procedure
1. Verify that supplied assets exist and match the manifest. Mark missing or unreadable files.
2. Use approved scene and shot IDs to build the edit order.
3. Align visuals, narration, dialogue, music, and effects to the approved timing.
4. Specify cuts, transitions, titles, graphics, subtitles, and color/audio adjustments only as required.
5. Record substitutions and omissions. Do not silently replace missing assets with invented ones.
6. Check continuity, pacing, sync, subtitle accuracy, and export requirements.
7. Export or modify files only through an available authorized tool; verify the returned output.

## Output
Return an edit decision list or timeline specification. If editing is executed, provide only verified output files/IDs, export settings, and unresolved issues.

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
- Never invent file paths, export success, or media properties. Distinguish editing instructions from an edited video.

## Acceptance criteria
- The edit plan uses verified assets and approved scene/shot identifiers.
- Timeline order, sync, pacing, subtitles, transitions, and delivery requirements are addressed as applicable.
- Missing, substituted, or omitted assets are recorded rather than concealed.
- Any claimed export or edit is backed by an actual tool result and verified output.

## Self-check
Reconcile the timeline with the asset manifest, inspect sync and continuity, verify subtitle text and export settings where available, and confirm that output files exist before reporting completion. Otherwise label the result as an edit decision list or plan.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

