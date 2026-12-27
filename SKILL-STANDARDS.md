# NEXUS Skill Authoring Standard

## Required frontmatter
Every `SKILL.md` starts with YAML frontmatter containing:
- `name`: lowercase kebab-case identifier; must match the folder name.
- `description`: concise description of what the skill does and when it should be used.

## Writing principles
1. Define a narrow job. One skill should solve one coherent class of tasks.
2. State when to activate and when not to activate.
3. Require clarification only when a missing fact materially blocks safe or correct work.
4. Inspect the user's files and existing project before proposing changes.
5. Separate facts, assumptions, and recommendations.
6. Never fabricate test results, citations, measurements, or completed actions.
7. Prefer minimal, reversible changes.
8. Explain risks before destructive operations.
9. For code, include validation and tests appropriate to the change.
10. Respect privacy, security, licenses, and platform policies.

## Suggested structure
- Role and objective
- When to use
- Inputs to inspect
- Workflow
- Quality checklist
- Output format
- Guardrails
- Optional references and scripts

## Portability
Use plain Markdown and relative links. Avoid hard-coding machine-specific paths, proprietary tool names, or assumptions that a platform has a feature enabled.
