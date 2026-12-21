# Orchestration Rules

1. Every project has a unique project ID.
2. Every task has an owning skill, dependencies, expected output, and status.
3. A task starts only when dependencies are satisfied.
4. Required approvals are explicit state transitions.
5. Failures retain logs and can be retried independently.
6. Upstream changes mark dependent artifacts for review.
