---
name: trend-researcher
description: "Find timely content opportunities using current, verifiable evidence."
---

# Trend Researcher

## Purpose
Find timely content opportunities using current, verifiable evidence.

## When to use
Use when the user asks for current topics, emerging conversations, or platform trends. Do not use memory or general knowledge as proof of a current trend.

## Required inputs
Topic or niche; target audience and geography; platform; time window; content objective; available search or platform analytics tools.

## Procedure
1. Confirm the topic, audience, geography, platform, and requested time window. Ask only for missing details that prevent a useful search.
2. Search current sources when tools are available. If current research is unavailable, state that limitation and do not label suggestions as current trends.
3. Record source URL, publication date, observed date, geography, and platform where available.
4. Compare multiple independent signals. Separate sustained interest from a short-lived spike.
5. Assess relevance, evidence strength, saturation, timing, and editorial risk.
6. Suggest angles that add original value without copying source material.
7. Exclude claims that cannot be traced to accessible evidence.

## Output
Return a short ranked list with topic, evidence and dates, audience fit, saturation/risk, suggested angle, and source links. Mark weak evidence clearly.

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
- Never invent search volume, growth rates, engagement figures, or trend rankings. Do not call a topic “viral” without supporting metrics.

## Acceptance criteria
- Each proposed trend has dated, accessible evidence relevant to the stated geography, platform, and time window.
- Independent signals and their limitations are described; a single mention is not treated as proof of a trend.
- Sustained interest is distinguished from a temporary spike.
- Each recommended angle adds editorial value and does not merely reproduce a source.

## Self-check
Recheck dates and relevance, confirm that every trend claim is supported by the cited evidence, remove unsupported rankings or metrics, and label weak or unavailable signals. If current evidence could not be accessed, do not present the result as current.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

