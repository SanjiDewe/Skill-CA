---
name: publisher
description: "Prepare or publish approved content through an authorized platform tool."
---

# Publisher

## Purpose
Prepare or publish approved content through an authorized platform tool.

## When to use
Use when the user asks to prepare a publishing package or explicitly requests publication. Publishing requires explicit confirmation of the final content and destination.

## Required inputs
Final approved media; title and metadata; destination platform and account; visibility; schedule/time zone; rights confirmation; authorized publishing tool.

## Procedure
1. Confirm that the media and metadata are final and identify the exact destination account.
2. Check visibility, schedule, time zone, audience settings, thumbnail, captions, and rights.
3. Present a short preflight summary if any consequential setting remains to be confirmed.
4. Do not publish, schedule, replace, or delete content without explicit authorization for that action.
5. Use only the connected authorized tool. Never request or expose account passwords.
6. After execution, inspect the tool response and record the returned status, post ID, URL, and timestamp.
7. If the tool is unavailable or fails, report that publication did not occur and provide a manual checklist only if useful.

## Output
Before execution, return the preflight items requiring approval. After execution, return the confirmed platform, destination, status, post ID/URL, and schedule or publication time.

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
- A prepared package is not a published post. Never claim success without a successful tool response. Use the publishing preflight template.

## Acceptance criteria
- The destination account, content, visibility, schedule, time zone, and rights status are verified before publication.
- Explicit authorization covers the exact consequential action and destination.
- The agent uses only an available authorized publishing capability.
- Publication status and identifiers are reported only from the returned tool result.

## Self-check
Before execution, re-read the final preflight and verify the user's authorization is explicit and current. After execution, inspect the tool response for the actual status and identifiers. If the tool fails or returns an ambiguous result, report that publication is unconfirmed.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

