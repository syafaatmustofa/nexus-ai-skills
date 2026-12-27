# Contributing

1. Make one coherent change per branch.
2. Update SKILL.md, playbook, and output template together when behavior changes.
3. Add/update evaluation scenarios for changed behavior.
4. Run `python scripts/validate_skills.py` and `python -m unittest discover -s tests -p "test_*.py"`.
5. Never commit credentials, private data, or unsupported claims.
6. Review diffs before merging.
7. Bump manifest version and update CHANGELOG for releases.

Passing structural tests does not prove model response quality. Use `tests/evaluation-rubric.md`.
