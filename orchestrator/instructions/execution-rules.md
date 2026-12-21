# Execution Rules

- Validate inputs before invoking a skill.
- Use schema-validated outputs for hand-offs.
- Keep provider-specific behavior inside integration adapters.
- Persist task state before and after external provider calls.
- Make generation requests idempotent where provider support allows.
