# Skill-CA

A provider-neutral library of reusable skills for content production.

Skill-CA follows the [Agent Skills](https://agentskills.io/) directory format. It contains skill instructions and optional supporting resources. It does not include an agent runtime, orchestration application, hosted service, or deployment infrastructure.

## Scope

The library covers creative discovery, planning, research, writing, visual development, media generation, post-production, quality review, and publishing preparation. Creative Discovery helps users clarify what they want before production begins.

The project follows a quality-driven completion standard: specialist skills define task-specific acceptance criteria, check their own work, and pass deliverables through evidence-based review and targeted revision when needed. The user's confirmed direction remains authoritative throughout the process.

Each skill has one defined responsibility, explicit inputs, an ordered procedure, a defined output, and clear limits. Skills must not invent missing facts, sources, tool results, or completed actions. When required information is unavailable, they must state the gap or ask for clarification.

## Skill catalog

### Planning
- [Creative Discovery](skills/planning/creative-discovery/SKILL.md) — iterative creative Q&A to clarify intent and explore directions.
- [Content Planner](skills/planning/content-planner/SKILL.md)
- [Audience Researcher](skills/planning/audience-researcher/SKILL.md)
- [Trend Researcher](skills/planning/trend-researcher/SKILL.md)

### Research
- [Fact Checker](skills/research/fact-checker/SKILL.md)

### Writing
- [Script Writer](skills/writing/script-writer/SKILL.md)

### Visual development
- [Visual Director](skills/visual-development/visual-director/SKILL.md)
- [Storyboard Creator](skills/visual-development/storyboard-creator/SKILL.md)
- [Shot Planner](skills/visual-development/shot-planner/SKILL.md)

### Media generation
- [Image Generator](skills/media-generation/image-generator/SKILL.md)
- [Video Generator](skills/media-generation/video-generator/SKILL.md)
- [Voice Generator](skills/media-generation/voice-generator/SKILL.md)
- [Audio Designer](skills/media-generation/audio-designer/SKILL.md)

### Post-production
- [Video Editor](skills/post-production/video-editor/SKILL.md)

### Quality assurance
- [Quality Controller](skills/quality-assurance/quality-controller/SKILL.md)

### Publishing
- [Thumbnail Designer](skills/publishing/thumbnail-designer/SKILL.md)
- [Metadata Optimizer](skills/publishing/metadata-optimizer/SKILL.md)
- [Publisher](skills/publishing/publisher/SKILL.md)

## Use

1. Select the skill that matches the task.
2. Read its `SKILL.md` and any required supporting files.
3. Install the skill using the method supported by your agent.
4. Provide the required inputs and configure any tools it needs.

A skill does not grant access to external services, accounts, files, or paid models. Those capabilities must be available through the host agent.

## Standards

- [Skill Authoring Standard](docs/skill-authoring-standard.md)
- [Quality-Driven Completion](docs/quality-driven-completion.md)
- [Compatibility](docs/compatibility.md)
- [Quality Checklist](docs/quality-checklist.md)
- [Contributing](CONTRIBUTING.md)

All repository documentation and skill instructions are maintained in English. Contributions require review and approval by the repository maintainer before merging.

## Status

The library is under development. Inclusion in the catalog is not a claim that a skill has been fully validated or is production-ready.

## License

Copyright 2026 Sanji Dewe.

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
