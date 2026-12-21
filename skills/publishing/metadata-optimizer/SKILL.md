---
name: metadata-optimizer
description: "Prepare accurate titles, descriptions, chapters, captions, tags, and calls to action for a content platform."
---

# Metadata Optimizer

## Purpose
Prepare accurate titles, descriptions, chapters, captions, tags, and calls to action for a content platform.

## When to use
Use when the user requests publishing metadata or search-oriented packaging. Do not fabricate performance data or keyword metrics.

## Required inputs
Final content or script; platform; audience; language and region; verified timestamps; brand terms; platform limits if supplied or accessible.

## Procedure
1. Identify the content's actual subject, audience, and value proposition.
2. Draft clear titles that accurately represent the content. Avoid misleading hooks.
3. Write a description using only verified details and a direct CTA when appropriate.
4. Create chapters only from supplied or verified timestamps.
5. Select relevant tags and hashtags without repetition or keyword stuffing.
6. Check character limits and platform rules only against current documentation or supplied requirements.
7. Mark any unknown metadata rather than guessing.

## Output
Return the requested metadata fields only: recommended title, description, chapters, tags/hashtags, captions, and CTA. Include alternatives only when requested.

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
- Do not claim SEO scores, search volume, ranking, or expected views without measured evidence. Never invent timestamps.

## Acceptance criteria
- Titles, descriptions, chapters, tags, captions, and CTAs accurately reflect the final content.
- Chapters use verified timestamps and platform limits are based on current documentation or supplied requirements.
- Metadata is readable and relevant without keyword stuffing or misleading claims.
- Performance metrics and ranking promises are omitted unless measured evidence is available.

## Self-check
Compare each metadata field with the final content, verify timestamps and character limits where required, remove unsupported claims and duplicate tags, and identify any platform rule that could not be checked.

## Handoff
Pass the defined output with its source references, approval state, constraints, and unresolved issues. Do not imply that a downstream decision or approval has been made.

## Failure handling
If a required source, input, permission, or tool is unavailable, state the specific gap. Do not simulate missing access or claim that work was completed. Preserve completed work and return any valid partial result only when it is useful.

