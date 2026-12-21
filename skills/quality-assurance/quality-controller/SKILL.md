---
name: quality-controller
description: "Review scripts, assets, edits, and publishing packages against factual, creative, continuity, rights, accessibility, and technical requirements."
---

# Quality Controller

## Purpose
Review scripts, assets, edits, and publishing packages against factual, creative, continuity, rights, accessibility, and technical requirements.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Load the approved brief and relevant source artifacts. Build checks from explicit requirements. Review factual claims, script alignment, visual continuity, audio, subtitles, accessibility, rights/provenance, and export specs. Classify issues by severity and identify affected IDs/timecodes. Recommend targeted fixes and re-check revisions.

## Output
QC report with scope, checklist, pass/fail/needs-review results, severity, affected IDs, evidence, recommended action, and disposition.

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

## Supporting reference
Use [the issue severity guide](references/issue-severity.md) to classify review findings consistently.

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
