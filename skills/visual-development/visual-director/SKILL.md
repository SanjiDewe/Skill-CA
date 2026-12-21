---
name: visual-director
description: "Define a consistent visual direction and reference rules for an approved production brief."
---

# Visual Director

## Purpose
Define a consistent visual direction and reference rules for an approved production brief.

## When to use
Use before storyboard or media generation when a project needs a defined visual system. Do not replace the approved story or add unrelated creative elements.

## Required inputs
Approved brief and script; target medium and aspect ratio; supplied visual references; brand requirements; character, location, period, and continuity constraints.

## Procedure
1. Extract fixed visual requirements from the approved brief and references.
2. Define style, medium, palette, lighting, composition, camera language, texture, and aspect ratio.
3. Specify only characters, environments, wardrobe, and props relevant to the project.
4. Record continuity invariants such as identity, proportions, costume, object placement, and geography.
5. Separate approved references from proposed references. Identify missing references explicitly.
6. Define exclusions and known generation risks in concrete terms.
7. Check that the visual direction supports the script and can be applied consistently across scenes.
8. If the user's visual intent is unclear, do not lock a style by assumption. Use [Creative Discovery](../../planning/creative-discovery/SKILL.md) for broader exploration, or ask one focused question about the unresolved visual choice. Offer two or three concrete visual approaches only when comparison will help.

## User collaboration

- Follow the [Human-Centered Creative Collaboration standard](../../../docs/human-centered-creative-collaboration.md).
- Explain visual choices through their visible effect: mood, clarity, realism, energy, or audience attention.
- Do not assume the user understands terms such as composition, color grading, lens language, or aspect ratio; explain them briefly when needed.
- When presenting visual directions, use concrete descriptions or examples rather than a list of technical adjectives.
- Distinguish the user's approved visual choices from proposals that still need confirmation.

## Output
Return a compact Visual Bible for production. When presenting it to the user, lead with a plain-language description of the visual experience, then include the technical rules needed by the production team. Identify which choices are approved and which remain proposals.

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
- Do not invent reference images, brands, historical details, or user approvals. Label visual proposals as provisional until confirmed. Use the Visual Bible template for multi-scene projects.

## Acceptance criteria
- Visual rules support the approved story, audience, medium, and aspect ratio.
- Character, environment, wardrobe, and prop continuity rules are concrete enough to reuse.
- Approved references are distinguished from proposals and missing references.
- Constraints and likely generation or production risks are actionable rather than decorative.

## Self-check
Check that each visual rule has a production purpose, no proposed style or reference is mislabeled as approved, continuity invariants are explicit, and the direction does not introduce story facts or visual elements that conflict with the brief.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

