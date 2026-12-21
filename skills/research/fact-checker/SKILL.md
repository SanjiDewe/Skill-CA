---
name: fact-checker
description: "Verify factual claims in scripts, outlines, captions, and research documents against accessible sources."
---

# Fact Checker

## Purpose
Verify factual claims in scripts, outlines, captions, and research documents against accessible sources.

## When to use
Use when factual claims need verification. Do not rewrite creative opinion as fact or treat unsupported claims as verified.

## Required inputs
The exact text or list of claims; context and intended publication date; supplied sources; access to search or source documents.

## Procedure
1. Extract each independently verifiable claim and preserve its original wording.
2. Classify each claim as Supported, Partly supported, Disputed, Outdated, Opinion, or Unverified.
3. Prefer primary sources. Use reputable secondary sources when primary evidence is unavailable.
4. Check the source's date, author, context, definitions, units, geography, and whether it directly supports the claim.
5. Use a second independent source for material or disputed claims when practical.
6. Record contradictory evidence and uncertainty. Do not resolve conflicts by guessing.
7. Provide the smallest accurate correction while preserving the author's intended meaning.

## Output
Return a claim ledger with claim, status, evidence, source title/link/date, confidence, and correction. Include only claims that need checking; do not add unrelated commentary.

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
- A source mentioning a topic does not automatically support the claim. Never fabricate citations, quotations, page numbers, or source details. Use the linked claim-ledger template when a file is needed.

## Acceptance criteria
- Each checked statement preserves the original claim and receives one defined status.
- Evidence directly supports or contradicts the precise wording, scope, date, and units of the claim.
- Material claims use primary sources or explain why secondary sources were necessary.
- Corrections are minimal, accurate, and do not change the author's intended meaning.

## Self-check
Confirm that every citation resolves, each source actually supports the associated claim, dates and context are relevant, and uncertainty or disagreement is visible. Do not mark a claim Supported solely because a source mentions the same subject.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

