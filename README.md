# NEXUS AI SKILLS

Personal, portable library of task-specific Agent Skills.

**Current version: 0.2.0**

## Goals
- Keep skill source files in one maintainable library.
- Use Git for history and review.
- Sync a working copy with Google Drive.
- Install supported skills into Codex and other Agent Skills-compatible environments.
- Reuse the same skill instructions in ChatGPT where the account and client support Skills or where the content is provided as project/reference material.

## Important compatibility note
This repository uses the open Agent Skills folder convention (`SKILL.md` plus optional resources).
A folder in Google Drive does not automatically install or activate a skill in ChatGPT.
Codex can use skills placed in its configured skills directory. ChatGPT availability and installation depend on the Skills feature and account/workspace rollout. A normal ChatGPT conversation can read an uploaded `SKILL.md`, but that is not the same as installing it globally.
This repository does not pretend that a `SKILL.md` folder is itself an OpenAI Plugin. Plugins/apps are a separate integration mechanism and require their own implementation and authorization.

## Included skills
1. `software-architect`
2. `fullstack-developer`
3. `ai-engineer`
4. `data-analyst`
5. `iot-engineer`
6. `prompt-engineer`
7. `thesis-assistant`
8. `business-strategist`
9. `automation-engineer`
10. `ui-ux-designer`

## Practical playbooks
Each of the 10 skills now includes a `references/PLAYBOOK.md` with an actionable operating procedure. Scenario-based review cases are in `tests/skill-scenarios.md`.

## Validation and CI
Run `python scripts/validate_skills.py` from the repository root. GitHub Actions runs this validator on pushes and pull requests targeting `main`.

## Folder convention
Each skill contains:
- `SKILL.md`: activation description, workflow, guardrails, and output expectations.
- `references/`: optional deeper reference material.
- `scripts/`: optional helper scripts. Scripts are examples and must be reviewed before use.
- `assets/`: optional templates and supporting assets.

## Quick start
1. Extract this ZIP.
2. Keep the master copy in Google Drive, for example `My Drive/NEXUS-AI-SKILLS/`.
3. Create a private GitHub repository and commit this folder.
4. For Codex, copy or link individual skill folders into `$HOME/.agents/skills/` (Windows: `%USERPROFILE%\.agents\skills\`).
5. Restart or refresh the agent session if a newly added skill is not detected.
6. In ChatGPT, use the skill through the Skills feature if available; otherwise upload or attach the relevant `SKILL.md` to a conversation or add its instructions to a project.

## Maintenance
- Edit the source in the repository, not multiple independent copies.
- Validate frontmatter with `python scripts/validate_skills.py`.
- Review every script before running it.
- Never place API keys, passwords, personal data, or production credentials in this repository.
