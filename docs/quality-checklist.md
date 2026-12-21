# Skill Quality Checklist

Use this checklist during authoring, review, and release. A checked item must be supported by the package or evaluation evidence.

## Package integrity
- [ ] Directory name matches frontmatter `name`.
- [ ] Frontmatter is valid and the description states task and activation context.
- [ ] Required supporting resources exist and are linked.
- [ ] Local Markdown links resolve.
- [ ] No duplicate skill names or contradictory instructions exist.

## Scope and method
- [ ] The skill has one clear responsibility and explicit activation/non-activation boundaries.
- [ ] Required and optional inputs are distinguished.
- [ ] Procedure contains actionable specialist methods, decision rules, and stop conditions.
- [ ] Tool dependencies and unavailable-tool behavior are explicit.
- [ ] The skill does not claim to provide orchestration or capabilities belonging to a host runtime.

## Deliverable quality
- [ ] Output format and required fields are explicit.
- [ ] Acceptance criteria are specific, observable, and task-dependent.
- [ ] A self-check is defined and occurs before handoff.
- [ ] Mandatory requirements are distinguished from optional polish.
- [ ] Failure handling preserves valid partial work and exposes material limitations.
- [ ] Handoff preserves identifiers, versions, constraints, evidence, dependencies, and approval state.

## Evidence and integrity
- [ ] No facts, sources, citations, metrics, files, tool results, assets, or success claims are fabricated.
- [ ] Facts, source claims, interpretations, assumptions, and unknowns are distinguishable.
- [ ] Conflicting or weak evidence is handled explicitly.
- [ ] Rights, attribution, consent, and provenance are addressed where relevant.
- [ ] External actions require explicit authorization.

## Collaboration
- [ ] The agent uses the requested user-facing language; otherwise it follows the user's current language.
- [ ] Questions are material, non-repetitive, and proportionate.
- [ ] The agent contributes useful options or recommendations when appropriate.
- [ ] Proposals are not presented as user decisions.
- [ ] Feedback explains the issue, its impact, and a practical correction.
- [ ] The user retains control over creative direction and pace.

## Examples and resources
- [ ] Examples demonstrate realistic inputs, decisions, outputs, and limitations.
- [ ] Templates contain only fields needed by the downstream task.
- [ ] Supporting resources agree with the skill's current instructions.
- [ ] No example implies unavailable tools, invented evidence, or automatic approval.

## Validation and release
- [ ] Structural validation passes.
- [ ] Relevant scenario tests have been run in each claimed host.
- [ ] Baseline comparisons and critical failures are recorded where applicable.
- [ ] Host-specific limitations are documented.
- [ ] A maintainer has reviewed and approved the release.
