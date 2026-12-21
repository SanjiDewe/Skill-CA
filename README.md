# Skill-CA

> **A curated library of production-grade AI skills for content creation, designed for open-source distribution.**

Skill-CA provides modular skills that help AI agents plan, research, write, design, generate, edit, review, and prepare content for publication. It is a **skills-only project**: the repository distributes skill instructions and supporting resources, not an application runtime, hosted service, or deployment platform.

[Skill catalog](#skill-catalog) · [Getting started](#getting-started) · [Contributing](CONTRIBUTING.md) · [Authoring standard](docs/skill-authoring-standard.md)

---

## What is Skill-CA?

Reliable content production requires more than one broad prompt. Each skill in Skill-CA has a focused responsibility, clear activation context, required inputs, an actionable procedure, output expectations, constraints, and quality checks.

The repository follows the open [Agent Skills](https://agentskills.io/) directory format as its foundation. Individual skills may include optional references, examples, templates, scripts, and assets when they materially improve execution.

### Scope

| Included | Not included |
| --- | --- |
| Reusable Agent Skills | Agent runtime or orchestrator application |
| Skill references, examples, and templates | Hosted API or SaaS product |
| Optional helper scripts and assets | Deployment infrastructure |
| Provider-agnostic instructions | Required dependency on one model or vendor |
| Skill quality and compatibility guidance | Bundled video-generation engine |

## Design principles

- **Focused responsibility:** one skill solves one well-defined class of tasks.
- **Portable by default:** avoid vendor-specific assumptions unless explicitly required.
- **Explicit constraints:** state what the agent must preserve, avoid, and verify.
- **Structured outputs:** provide reusable formats where consistency matters.
- **Progressive disclosure:** keep `SKILL.md` actionable; move detail into references.
- **Human control:** require review for consequential creative, factual, rights, or publishing decisions.
- **Honest capability claims:** distinguish instructions from tools and model capabilities.

## Getting started

1. Browse the [skill catalog](#skill-catalog).
2. Choose the skill relevant to your task.
3. Read its `SKILL.md` and linked supporting files.
4. Install or copy the skill using the method supported by your AI agent.
5. Provide the required inputs and connect any tools the skill expects.

A skill provides instructions; it does not automatically grant access to external services, paid models, local files, or publishing accounts. Those capabilities depend on the host agent and its configured tools.

## Skill catalog

### Planning
| Skill | Purpose |
| --- | --- |
| [Content Planner](skills/planning/content-planner/SKILL.md) | Turn a brief into a clear content plan and creative requirements. |
| [Audience Researcher](skills/planning/audience-researcher/SKILL.md) | Define audience needs, context, and content implications. |
| [Trend Researcher](skills/planning/trend-researcher/SKILL.md) | Identify timely topics and validate trend opportunities. |

### Research
| Skill | Purpose |
| --- | --- |
| [Fact Checker](skills/research/fact-checker/SKILL.md) | Verify claims, assess sources, and document uncertainty. |

### Writing
| Skill | Purpose |
| --- | --- |
| [Script Writer](skills/writing/script-writer/SKILL.md) | Create structured scripts for long- and short-form content. |

### Visual development
| Skill | Purpose |
| --- | --- |
| [Visual Director](skills/visual-development/visual-director/SKILL.md) | Define a consistent visual language and visual bible. |
| [Storyboard Creator](skills/visual-development/storyboard-creator/SKILL.md) | Translate approved scripts into scene-by-scene storyboards. |
| [Shot Planner](skills/visual-development/shot-planner/SKILL.md) | Specify shots, framing, movement, and timing. |

### Media generation
| Skill | Purpose |
| --- | --- |
| [Image Generator](skills/media-generation/image-generator/SKILL.md) | Prepare controlled image-generation tasks. |
| [Video Generator](skills/media-generation/video-generator/SKILL.md) | Prepare scene-level video-generation instructions. |
| [Voice Generator](skills/media-generation/voice-generator/SKILL.md) | Produce consistent narration and dialogue audio. |
| [Audio Designer](skills/media-generation/audio-designer/SKILL.md) | Design music, ambience, and sound effects. |

### Post-production
| Skill | Purpose |
| --- | --- |
| [Video Editor](skills/post-production/video-editor/SKILL.md) | Assemble assets into a coherent edit and delivery master. |

### Quality assurance
| Skill | Purpose |
| --- | --- |
| [Quality Controller](skills/quality-assurance/quality-controller/SKILL.md) | Review factual, creative, continuity, rights, and technical quality. |

### Publishing
| Skill | Purpose |
| --- | --- |
| [Thumbnail Designer](skills/publishing/thumbnail-designer/SKILL.md) | Develop platform-aware thumbnail concepts. |
| [Metadata Optimizer](skills/publishing/metadata-optimizer/SKILL.md) | Prepare titles, descriptions, captions, and metadata. |
| [Publisher](skills/publishing/publisher/SKILL.md) | Prepare or execute approved publishing tasks when tools are available. |

## Repository structure

```text
Skill-CA/
├── skills/                 # Self-contained, installable skill packages
│   ├── planning/
│   ├── research/
│   ├── writing/
│   ├── visual-development/
│   ├── media-generation/
│   ├── post-production/
│   ├── quality-assurance/
│   └── publishing/
├── docs/                   # Standards, compatibility, and contributor guidance
├── examples/               # Worked examples and composition recipes
├── scripts/                # Optional repository validation utilities
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── CHANGELOG.md
```

A skill directory must contain `SKILL.md`. Supporting directories such as `references/`, `examples/`, `templates/`, `scripts/`, and `assets/` are optional and should be included only when useful.

## Compatibility and provider neutrality

The canonical format is Agent Skills: a skill directory with a `SKILL.md` containing YAML frontmatter with `name` and `description`. Optional resources extend the package without changing its core identity.

Skills are provider-agnostic where practical. A skill may describe web research, image generation, video generation, audio synthesis, or publishing, but the host agent must have the corresponding tool or integration.

See [Compatibility and format](docs/compatibility.md).

## Quality and safety

Before a skill is considered stable, it should have valid frontmatter, a precise activation description, clear procedures and outputs, relevant examples, documented limitations, and no hard-coded secrets or unsupported capability claims.

See the [authoring standard](docs/skill-authoring-standard.md) and [quality checklist](docs/quality-checklist.md).

## Project status

Skill-CA is under active development. A skill's presence in the catalog does not by itself mean it is production-ready. Each skill should state its maturity and validation status as it progresses.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before adding or changing a skill.

## License

A repository-wide open-source license has not yet been selected. Until a license is added, do not assume the contents are available for unrestricted reuse. See the maintainers before redistributing or incorporating these materials.
