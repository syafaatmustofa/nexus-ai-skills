#!/usr/bin/env python3
"""Dependency-free structural validator for NEXUS AI SKILLS."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("Objective", "Use when", "Workflow", "Guardrails", "Expected output")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"manifest.json: {exc}"]

    skills = manifest.get("skills")
    if not isinstance(skills, list) or not skills:
        return ["manifest.json: skills must be a non-empty list"]
    if len(skills) != len(set(skills)):
        errors.append("manifest.json: duplicate skill names")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
        errors.append("manifest.json: version must follow semantic versioning")

    skills_root = root / "skills"
    folders = sorted(p.name for p in skills_root.iterdir() if p.is_dir()) if skills_root.is_dir() else []
    if sorted(skills) != folders:
        errors.append(f"manifest skills/folders mismatch: {sorted(skills)} != {folders}")

    for name in skills:
        if not isinstance(name, str) or not SLUG.fullmatch(name):
            errors.append(f"invalid skill slug: {name!r}")
            continue
        folder = skills_root / name
        skill_file = folder / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{name}: SKILL.md missing")
            continue
        content = skill_file.read_text(encoding="utf-8")
        fm = re.match(r"^---\n(.*?)\n---\n", content, re.S)
        if not fm:
            errors.append(f"{name}: missing/invalid frontmatter")
        else:
            front = fm.group(1)
            n = re.search(r"^name:\s*(.+?)\s*$", front, re.M)
            d = re.search(r"^description:\s*(.+?)\s*$", front, re.M)
            if not n or n.group(1).strip("\"'") != name:
                errors.append(f"{name}: frontmatter name mismatch")
            if not d or not d.group(1).strip("\"'") or len(d.group(1).strip("\"'")) > 1024:
                errors.append(f"{name}: description missing/empty/over 1024 chars")
        for heading in REQUIRED:
            if not re.search(rf"^##\s+{re.escape(heading)}\s*$", content, re.M):
                errors.append(f"{name}: required heading ## {heading} missing")
        for subdir in ("references", "scripts", "assets"):
            if not (folder / subdir).is_dir():
                errors.append(f"{name}: {subdir}/ missing")
        for relative in ("references/PLAYBOOK.md", "assets/OUTPUT-TEMPLATE.md"):
            target = folder / relative
            if not target.is_file() or not target.read_text(encoding="utf-8").strip():
                errors.append(f"{name}: {relative} missing/empty")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
            if "://" not in target and not target.startswith("#"):
                local = (skill_file.parent / target.split("#", 1)[0]).resolve()
                if not local.is_file():
                    errors.append(f"{name}: broken relative link {target}")

    try:
        data = json.loads((root / "tests/scenarios.json").read_text(encoding="utf-8"))
        cases = data.get("scenarios", [])
        seen = set()
        for case in cases:
            for key in ("id", "skill", "prompt", "must_include", "must_avoid"):
                if key not in case:
                    errors.append(f"scenario missing field {key}")
            if case.get("skill") not in skills:
                errors.append(f"scenario {case.get('id')}: unknown skill")
            if case.get("id") in seen:
                errors.append(f"duplicate scenario id: {case.get('id')}")
            seen.add(case.get("id"))
        if len(cases) < len(skills):
            errors.append("scenarios.json: need at least one scenario per skill")
    except (OSError, json.JSONDecodeError, AttributeError, TypeError) as exc:
        errors.append(f"tests/scenarios.json invalid: {exc}")

    for required in ("tests/evaluation-rubric.md", "CONTRIBUTING.md", "CHANGELOG.md"):
        if not (root / required).is_file():
            errors.append(f"{required} missing")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Validation passed: manifest, skill packages, links, templates, and scenarios are consistent.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
