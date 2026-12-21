## UNDER DEVELOPMENT - BY SANJI DEWE

autonomous-CC/
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
│
├── config/
│   ├── agent.config.yaml
│   ├── provider.config.yaml
│   ├── workflow.config.yaml
│   └── quality.config.yaml
│
├── orchestrator/
│   ├── SKILL.md
│   ├── instructions/
│   │   ├── orchestration-rules.md
│   │   ├── approval-rules.md
│   │   ├── execution-rules.md
│   │   └── error-handling.md
│   └── workflows/
│       ├── full-production.md
│       ├── short-form-production.md
│       └── revision-workflow.md
│
├── skills/
│   │
│   ├── 01-content-planner/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   ├── templates/
│   │   └── examples/
│   │
│   ├── 02-audience-researcher/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── templates/
│   │
│   ├── 03-trend-researcher/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── templates/
│   │
│   ├── 04-fact-checker/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── templates/
│   │
│   ├── 05-script-writer/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   ├── templates/
│   │   └── examples/
│   │
│   ├── 06-visual-director/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── templates/
│   │
│   ├── 07-storyboard-creator/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── templates/
│   │
│   ├── 08-shot-planner/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── templates/
│   │
│   ├── 09-image-generator/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── providers/
│   │
│   ├── 10-video-generator/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── providers/
│   │
│   ├── 11-voice-generator/
│   │   ├── SKILL.md
│   │   └── providers/
│   │
│   ├── 12-audio-designer/
│   │   ├── SKILL.md
│   │   └── providers/
│   │
│   ├── 13-video-editor/
│   │   ├── SKILL.md
│   │   ├── instructions/
│   │   └── templates/
│   │
│   ├── 14-quality-controller/
│   │   ├── SKILL.md
│   │   ├── checks/
│   │   └── evaluation-rules/
│   │
│   ├── 15-thumbnail-designer/
│   │   ├── SKILL.md
│   │   └── templates/
│   │
│   ├── 16-metadata-optimizer/
│   │   ├── SKILL.md
│   │   └── templates/
│   │
│   └── 17-publisher/
│       ├── SKILL.md
│       └── providers/
│
├── schemas/
│   ├── content-brief.schema.json
│   ├── research.schema.json
│   ├── script.schema.json
│   ├── visual-bible.schema.json
│   ├── storyboard.schema.json
│   ├── shot-list.schema.json
│   ├── asset-manifest.schema.json
│   ├── qc-report.schema.json
│   └── project-state.schema.json
│
├── templates/
│   ├── content-brief/
│   ├── documentary/
│   ├── educational/
│   ├── storytelling/
│   ├── advertisement/
│   └── social-media/
│
├── integrations/
│   ├── llm/
│   ├── image/
│   ├── video/
│   ├── voice/
│   ├── music/
│   ├── storage/
│   └── publishing/
│
├── shared/
│   ├── prompts/
│   ├── reference-assets/
│   ├── visual-guidelines/
│   └── production-rules/
│
├── tests/
│   ├── schemas/
│   ├── workflows/
│   ├── skills/
│   └── quality/
│
└── docs/
    ├── architecture.md
    ├── workflow-documentation.md
    ├── skill-documentation.md
    ├── provider-integration.md
    └── quality-standards.md