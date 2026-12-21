---
name: publisher
description: "Prepare or publish approved content through a connected platform tool when the user explicitly authorizes the action."
---

# Publisher

## Purpose
Prepare or publish approved content through a connected platform tool when the user explicitly authorizes the action.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Verify final approval, destination account, visibility, schedule, title, description, thumbnail, captions, rights, and platform requirements. Present a preflight summary. Execute only through an authorized tool after explicit permission. Capture returned post ID, URL, status, and timestamp. If no tool exists, provide a manual checklist.

## Output
Publishing preflight checklist and, after confirmed execution, publication record with destination, post ID/URL, timestamp, visibility, and returned status.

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

## Supporting template
Use [the publishing preflight checklist](templates/publishing-preflight.md) before any authorized publication action.

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
