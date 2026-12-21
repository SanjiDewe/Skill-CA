---
name: content-planner
description: "Turn a user idea, topic, or brief into a structured content plan before production."
---

# Content Planner

## Purpose
Turn a user idea, topic, or brief into a structured content plan before production.

## When to use
Use when the user needs a production-ready content plan. Do not use to research factual claims or write the final script.

## Required inputs
User objective or idea; audience; platform; format and duration; language; constraints; approved research or source material, if available.

## Procedure
1. Extract the requested outcome and explicit constraints.
2. Record known values. Mark missing values as unknown; do not infer audience, platform, budget, dates, or goals.
3. Assess whether the user has a clear creative direction. If the idea is exploratory, key preferences are unclear, or several directions could lead to substantially different work, use [Creative Discovery](../creative-discovery/SKILL.md) before planning. Do not force discovery when the brief is clear or the user wants direct execution.
4. During discovery, ask one useful question at a time. Offer a small number of distinct options only when they help the user express a preference. Treat suggestions as provisional until the user confirms them.
5. Use the confirmed creative brief as the source of approved direction. Keep tentative choices and unresolved questions separate.
6. Define the audience, content promise, key message, format, structure, deliverables, and success criteria from supplied information.
7. Separate required decisions from optional recommendations. Check feasibility and dependencies.
8. Return the plan without adding production assets or research the user did not request.

## User guidance

- Follow the [Human-Centered Creative Collaboration standard](../../../docs/human-centered-creative-collaboration.md).
- Explain the plan as a practical path the user can understand, not as an unexplained production framework.
- Briefly explain why major structural choices support the user's goal.
- Separate decisions the user has made from recommendations that still need their approval.
- If the plan introduces unfamiliar terms, explain them in plain language.

## Output
Return a concise content plan with: objective, audience, platform/format, content promise, key message, structure, deliverables, constraints, open questions, and success criteria. Present a short plain-language overview first, then the production details needed to use the plan. Briefly explain any important recommendation and its trade-off. Carry forward the creative brief's approval status and references. Use “Not specified” for material missing inputs.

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
- Preserve approved upstream decisions. Do not present recommendations as user-approved decisions.

## Acceptance criteria
- The plan follows the user's objective and the latest approved creative direction.
- Audience, content promise, message, format, structure, deliverables, constraints, and success criteria are defined where material.
- Recommendations are separated from confirmed decisions and include a practical rationale.
- Dependencies, unknowns, and feasibility risks are visible.
- The plan is actionable by the next production skill without pretending research or production has already occurred.

## Self-check
Trace each major planning choice to the brief or label it as a recommendation. Check scope, runtime/format fit, deliverable dependencies, and consistency with approved decisions. Remove unnecessary planning detail and identify only the open questions that could change the next stage.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

