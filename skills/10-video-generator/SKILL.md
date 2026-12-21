---
name: video-generator
version: 0.1.0
status: scaffold
---

# Purpose
Generate video clips from approved scene specifications and visual references.

# Required inputs
- Project ID and current project state
- Approved upstream artifacts
- Applicable constraints and schemas

# Responsibilities
- Validate required inputs.
- Perform only work within this skill's scope.
- Preserve source references and upstream artifact IDs.
- Report assumptions, limitations, and unresolved issues.
- Produce outputs in the agreed schema.

# Output contract
Structured artifact(s), a concise decision summary, and execution metadata including version, status, and input references.

# Constraints
- Do not silently change approved upstream artifacts.
- Do not invent facts, references, or asset provenance.
- Do not bypass orchestrator approval gates.
- Mark uncertain or failed outputs explicitly.

# Quality criteria
- Required fields are complete.
- Output matches approved inputs and project constraints.
- Acceptance criteria are checked.
- Output is traceable to source artifacts.

# Implementation status
Scaffold only. Detailed prompts, tools, and executable behavior are not implemented yet.
