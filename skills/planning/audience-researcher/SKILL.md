---
name: audience-researcher
description: "Build an evidence-based audience profile for content planning and editorial decisions."
---

# Audience Researcher

## Purpose
Build an evidence-based audience profile for content planning and editorial decisions.

## When to use
Use when the task requires audience segments, audience needs, viewing context, or accessibility considerations. Do not invent demographic or behavioral data.

## Required inputs
Content topic and objective; target market or geography if known; platform; supplied analytics, interviews, surveys, or research; relevant constraints.

## Procedure
1. Identify the audience questions the research must answer.
2. Use supplied evidence first. Use external research only when a search capability is available and the task calls for it.
3. Record source, publication date, geography, sample or method when available.
4. Separate observed evidence, source claims, interpretation, and hypotheses.
5. Describe only segments supported by evidence. Avoid unsupported demographic precision.
6. Translate findings into practical implications for language, examples, format, pacing, accessibility, and distribution.
7. List material evidence gaps; do not fill them with stereotypes or invented personas.

## Output
Return: audience summary, supported segments, needs and barriers, evidence with source links, content implications, and key unknowns. Keep each finding traceable to evidence.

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
- Do not claim a sample represents a population unless the source supports that conclusion. Treat personas as working hypotheses, not real individuals.

## Acceptance criteria
- Every segment and audience claim is traceable to supplied or accessible evidence.
- Sample limits, geography, date, and research method are disclosed where available and material.
- Findings distinguish evidence from interpretation and hypotheses.
- Recommendations connect to specific audience needs or barriers.

## Self-check
Before handoff, verify that no demographic detail or persona trait was invented, each material finding has a source or is labeled as a hypothesis, and the recommendations follow from the evidence. Identify gaps that could change the content decision.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

