# NEXUS AI SKILLS

Portable personal library of 10 task-focused Agent Skills.

**Release: 1.0.0 — Stable package baseline**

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

## Included in each skill
- `SKILL.md`: activation conditions, workflow, expected output, guardrails.
- `references/PLAYBOOK.md`: operating procedure.
- `assets/OUTPUT-TEMPLATE.md`: reusable deliverable template.

The repository also includes scenario-based evaluation, a scoring rubric, automated validation, unit tests, and a Windows installer.

## Install on Windows
Run PowerShell from the repository root:

```powershell
python scripts/validate_skills.py
python -m unittest discover -s tests -p "test_*.py"
.\scripts\install_skills.ps1
```

Install one skill only:

```powershell
.\scripts\install_skills.ps1 -Skill iot-engineer
```

Default destination: `%USERPROFILE%\.agents\skills`. Override with `-Destination "D:\AgentSkills"`. Existing skill folders are backed up before replacement.

## ChatGPT compatibility
This follows the Agent Skills folder convention. It is not an OpenAI Plugin, and storing it in Google Drive does not automatically activate it in ChatGPT. Use a Skills installation flow only if available in your account/client. Otherwise attach the relevant skill files to a chat or Project; this supplies context, not global installation.

## Validation
```bash
python scripts/validate_skills.py
python -m unittest discover -s tests -p "test_*.py"
```
GitHub Actions runs both checks on pushes and pull requests to `main`.

## Evaluate actual model behavior
Static checks verify repository consistency, not the intelligence or reliability of model responses. Run every case in `tests/scenarios.json` on the target model/platform and score it using `tests/evaluation-rubric.md`. Record model, date, skill version, response, and scores. Any critical safety or fabrication failure is an automatic fail.

## Maintenance
See `CONTRIBUTING.md` and `CHANGELOG.md`. Keep GitHub as the source of truth and Google Drive as backup/sync, not a separately edited master. Never commit credentials or private customer data.
