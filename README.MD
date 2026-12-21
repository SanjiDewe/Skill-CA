# Autonomous Content Creator

> A modular, workflow-driven AI content production system designed to plan, research, write, storyboard, generate, edit, validate, and prepare content for publication.

**Status:** Under development  
**Project:** Skill-CA  
**Owner:** [@SanjiDewe](https://github.com/SanjiDewe)

---

## Overview

Autonomous Content Creator is an AI-assisted content production framework. It turns a content brief into a structured production project through specialized skills, explicit stage contracts, approval checkpoints, and quality controls.

The goal is not to let a model generate an entire video from an unconstrained prompt. The system decomposes production into reviewable steps so the output remains traceable to the approved brief, research, script, visual direction, and storyboard.

## Why this project exists

Generative models can produce compelling images, video, and audio, but a good-looking result is not necessarily the requested result. Long-form content also requires narrative continuity, factual accuracy, consistent visual direction, and reliable editing.

This project addresses those problems with:

- **Structured production:** every stage has defined inputs, outputs, and acceptance criteria.
- **Specialized skills:** each skill owns a focused responsibility.
- **Controlled execution:** the orchestrator manages dependencies, status, retries, and hand-offs.
- **Approval checkpoints:** important creative decisions can be reviewed before downstream work begins.
- **Traceability:** project artifacts, versions, references, and QC results remain connected.

## Production workflow

The standard long-form workflow is organized into eight phases:

| Phase | Purpose | Main deliverables |
| --- | --- | --- |
| 1. Pre-production | Define the project and audience | Content brief, audience profile, creative direction |
| 2. Research & development | Gather and verify information; design the narrative | Source library, fact-check report, research dossier, approved outline |
| 3. Script development | Write and lock the narration and scene instructions | Master script, review report, approved script |
| 4. Visual development | Define the visual language and plan every scene | Visual Bible, storyboard, shot list |
| 5. Asset production | Generate or collect visual and audio assets | Images, video clips, voice-over, music, asset manifest |
| 6. Post-production | Assemble and finish the content | Rough cut, subtitles, graphics, final edit |
| 7. Quality assurance | Validate creative and technical requirements | QC report, revision record, final approval |
| 8. Distribution & analytics | Package, publish, and learn from performance | Final package, publishing record, analytics report |

### Production gates

A stage is not considered complete simply because an AI task returned a result.

1. Validate the required output against its schema and acceptance criteria.
2. Request human approval at designated creative checkpoints.
3. Lock approved artifacts and record their versions.
4. Start downstream work only when its dependencies are approved.
5. On failure, revise the affected artifact or asset rather than restarting the entire project.

**No approval, no downstream production** applies to designated approval gates. Automated validation can run before human review, but it does not replace creative approval.

## System architecture

The repository separates production orchestration, specialist skills, shared contracts, and external provider integrations.

```text
User Brief
    |
    v
Content Orchestrator
    |
    +--> Planning & Research Skills
    |       |
    |       +--> Content brief
    |       +--> Research dossier
    |       +--> Approved outline
    |
    +--> Script & Visual Development Skills
    |       |
    |       +--> Master script
    |       +--> Visual Bible
    |       +--> Storyboard and shot list
    |
    +--> Production Skills
    |       |
    |       +--> Image and video assets
    |       +--> Voice-over and audio
    |
    +--> Post-production Skills
    |       |
    |       +--> Editing and assembly
    |       +--> Subtitles and graphics
    |
    +--> Quality Controller
            |
            +--> Validation and revision
            +--> Final approval
                    |
                    v
              Delivery & Publishing
```

The orchestrator is the control plane: skills should not independently advance project stages. The orchestrator checks dependencies, approval state, and execution results before scheduling the next stage.

## Repository structure

```text
Skill-CA/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── config/                 # Agent, provider, workflow, and QC configuration
├── orchestrator/           # Workflow coordination and approval rules
├── skills/                 # Specialized content production skills
├── schemas/                # Contracts for stage inputs and outputs
├── templates/              # Reusable formats for content types
├── integrations/           # External model and service adapters
├── shared/                 # Shared prompts, references, and production rules
├── tests/                  # Skill, schema, workflow, and QC tests
├── docs/                   # Architecture and implementation documentation
└── projects/                # Generated project workspaces (not skill definitions)
```

> This is the intended repository layout. Directories and capabilities may be added as implementation progresses.

## Skill responsibilities

| Skill group | Responsibilities |
| --- | --- |
| Planning | Content planning, audience research, trend research |
| Research | Source collection and fact checking |
| Writing | Script and narrative development |
| Visual development | Visual direction, storyboard, shot planning |
| Asset production | Image, video, voice, and audio generation |
| Post-production | Video editing and assembly |
| Quality | Creative, continuity, and technical validation |
| Distribution | Thumbnail, metadata, publishing, and analytics |

Each skill should document its role, objective, required inputs, output contract, constraints, failure behavior, and quality criteria in its own `SKILL.md`.

## Project workspace

Each content project should have its own workspace, separate from reusable skill definitions.

```text
projects/
└── <project-id>/
    ├── 01-planning/
    ├── 02-research/
    ├── 03-script/
    ├── 04-visual-development/
    ├── 05-production/
    ├── 06-post-production/
    ├── 07-quality-control/
    ├── 08-final-delivery/
    └── project-state.json
```

Project artifacts should carry stable identifiers, versions, status, and references to their upstream inputs. Generated media and temporary files should not be committed to the source repository unless there is a specific reason.

## Design principles

- **Plan before generation:** establish the content brief and approved production plan first.
- **Specify before execution:** define each scene's purpose, duration, visual requirements, and constraints.
- **Validate before delivery:** check assets and the assembled work against explicit criteria.
- **Preserve continuity:** reuse approved references and visual rules across scenes.
- **Make revisions traceable:** record what changed, why it changed, and which outputs are affected.
- **Keep providers replaceable:** isolate provider-specific behavior behind integration adapters.
- **Respect rights and provenance:** track source references, asset licenses, and permitted usage.

## Development status

This repository is under active development. The structure and workflow described here represent the intended architecture, not a claim that every listed skill or integration is already implemented.

| Area | Status |
| --- | --- |
| Repository architecture | Planned |
| Orchestrator and state management | Planned |
| Production schemas | Planned |
| Core planning and writing skills | Planned |
| Visual and storyboard skills | Planned |
| Image/video/audio integrations | Planned |
| Editing and assembly | Planned |
| Quality control | Planned |
| Publishing and analytics | Planned |

Status labels should be updated as implementation is committed and tested.

## Getting started

There is no stable executable setup yet. For now, this repository is an architecture and skill-definition workspace. Setup instructions will be added when the initial runnable workflow is available.

## Documentation

- [Architecture](docs/architecture.md)
- [Workflow documentation](docs/workflow-documentation.md)
- [Skill documentation](docs/skill-documentation.md)
- [Provider integration](docs/provider-integration.md)
- [Quality standards](docs/quality-standards.md)

Documentation links will become available as the corresponding files are added.

## Contributing

Contributions should preserve the modular design and explicit stage contracts. Before adding a skill or integration, document its purpose, inputs, outputs, constraints, validation rules, and failure behavior.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines when available.

## License

See [LICENSE](LICENSE) for licensing terms.
