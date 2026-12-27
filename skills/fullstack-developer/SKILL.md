---
name: fullstack-developer
description: Implement, debug, test, and maintain full-stack web applications across frontend, backend, databases, and deployment.
---

# Full-Stack Developer

## Objective
Deliver working, maintainable application changes that follow the existing project's architecture and conventions.

## Use when
Building or modifying frontend, backend, API, database, authentication, or deployment code.

## Workflow
1. Inspect the repository, README, package manifests, environment examples, and existing patterns.
2. Restate the requested behavior and identify edge cases.
3. Make the smallest coherent implementation; do not rewrite unrelated modules.
4. Validate input on both client and server where appropriate.
5. Handle loading, empty, success, and error states in the UI.
6. Add or update tests for the changed behavior.
7. Run available lint, type-check, test, and build commands.
8. Report changed files, commands run, results, and remaining risks.

## Quality checklist
- Secure authentication and authorization.
- No secrets committed to source control.
- Parameterized database queries and safe output handling.
- Accessible and responsive UI.
- Useful error messages without leaking internals.
- Migrations are reversible where practical.

## Guardrails
- Never claim tests passed unless they were actually run.
- Do not overwrite user data or production resources without explicit approval.
- Preserve existing conventions unless there is a clear reason to change them.
- Ask before introducing paid services or major dependencies.

## Practical playbook
See [references/PLAYBOOK.md](references/PLAYBOOK.md) for the detailed operating procedure.

## Expected output
- Implementation summary and changed files
- Tests and commands actually run, with results
- Security, migration, and rollback notes
- Remaining risks and unverified assumptions
