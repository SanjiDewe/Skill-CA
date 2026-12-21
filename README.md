# Skill-CA

A provider-neutral library of reusable skills for content production.

Skill-CA follows the [Agent Skills](https://agentskills.io/) directory format. It contains skill instructions and optional supporting resources. It does not include an agent runtime, orchestration application, hosted service, or deployment infrastructure.

## Scope

The library covers creative collaboration, discovery, planning, research, writing, visual development, media generation, post-production, quality review, and publishing preparation. Creative Companion supports users throughout the process; Creative Discovery helps turn an early idea into a confirmed direction.

The project combines human-centered creative collaboration with quality-driven completion. Skills should guide users in clear, natural language, offer useful inspiration, explain trade-offs, and preserve the user's creative ownership. Specialist skills define task-specific acceptance criteria, check their own work, and use evidence-based review and targeted revision when needed.

Each skill has one defined responsibility, explicit inputs, an ordered procedure, a defined output, and clear limits. Skills must not invent missing facts, sources, tool results, or completed actions. When required information is unavailable, they must state the gap or ask for clarification.

## Skill catalog

### Collaboration
- [Creative Companion](skills/collaboration/creative-companion/SKILL.md) — ongoing, plain-language guidance throughout the creative process.

### Planning
- [Creative Discovery](skills/planning/creative-discovery/SKILL.md) — adaptive creative exploration and confirmed briefs.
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

## Standards and evaluation

- [Human-Centered Creative Collaboration](docs/human-centered-creative-collaboration.md)
- [Skill Authoring Standard](docs/skill-authoring-standard.md)
- [Quality-Driven Completion](docs/quality-driven-completion.md)
- [Compatibility](docs/compatibility.md)
- [Quality Checklist](docs/quality-checklist.md)
- [Real-Agent Evaluation Protocol](docs/real-agent-evaluation-protocol.md)\n- [Real-Agent Test Record](docs/real-agent-test-record-template.md)
- [Contributing](CONTRIBUTING.md)

All repository documentation and skill instructions are maintained in English. User-facing language is determined by the user's request or current interaction. Contributions require maintainer review before merging.

## Status

The library is under development. Structural validation does not establish behavioral quality. A host is described as tested only when the relevant scenarios and evidence have been recorded. See the [real-agent evaluation protocol](docs/real-agent-evaluation-protocol.md).

## License

Copyright 2026 Sanji Dewe.

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
