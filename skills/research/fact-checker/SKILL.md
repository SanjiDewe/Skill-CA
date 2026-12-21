---
name: fact-checker
description: "Verify factual claims in scripts, outlines, captions, and research documents against reliable sources."
---

# Fact Checker

## Purpose
Verify factual claims in scripts, outlines, captions, and research documents against reliable sources.

## When to use
Activate when the request matches the description and required context is available.

## Required inputs
- User goal and relevant constraints.
- Approved upstream material when this task depends on earlier decisions.
- Platform, audience, format, and language when relevant.
- Access to required tools or source material; state limitations if unavailable.

## Procedure
Extract claims and classify each as supported, partly supported, disputed, outdated, opinion, or unsupported. Prefer primary sources, then reputable secondary sources. Check date, context, units, names, and quotations. Record evidence, confidence, and precise corrections.

## Output
A claim ledger with claim ID, exact claim, status, evidence, source title/URL/date, confidence, recommended correction, and unresolved uncertainty.

## Quality checklist
- The result addresses the requested task and audience.
- Inputs, assumptions, and unresolved issues are explicit.
- Outputs are specific enough for another agent or human to use.
- Claims and references are not fabricated.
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
Use [the claim ledger CSV](templates/claim-ledger.csv) to track claim-level evidence and corrections.

## Related skills
Use related skills only when needed; preserve artifact IDs and versions across hand-offs.
