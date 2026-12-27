#!/usr/bin/env python3
"""Validate NEXUS AI SKILLS structure and minimum content requirements."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("Objective", "Use when", "Workflow", "Guardrails")


def main() -> int:
    errors: list[str] = []
    try:
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read manifest.json: {exc}")
        return 1

    if manifest.get("version") != "0.2.0":
        errors.append("manifest version must be 0.2.0")
    declared = manifest.get("skills", [])
    skills_root = ROOT / "skills"
    folders = sorted(p.name for p in skills_root.iterdir() if p.is_dir())
    if sorted(declared) != folders:
        errors.append(f"manifest skills do not match folders: {sorted(declared)} != {folders}")

    for name in declared:
        folder = skills_root / name
        skill_file = folder / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{name}: SKILL.md missing")
            continue
        content = skill_file.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---\n", content, re.S)
        if not match:
            errors.append(f"{name}: invalid or missing YAML frontmatter")
        else:
            front = match.group(1)
            name_match = re.search(r"^name:\s*(.+?)\s*$", front, re.M)
            desc_match = re.search(r"^description:\s*(.+?)\s*$", front, re.M)
            if not name_match or name_match.group(1).strip("\"'") != name:
                errors.append(f"{name}: frontmatter name mismatch")
            if not desc_match or len(desc_match.group(1).strip("\"'")) > 1024:
                errors.append(f"{name}: description missing or exceeds 1024 characters")
        for heading in REQUIRED:
            if not re.search(rf"^##\s+{re.escape(heading)}\s*$", content, re.M):
                errors.append(f"{name}: required section ## {heading} missing")
        for subdir in ("references", "scripts", "assets"):
            if not (folder / subdir).is_dir():
                errors.append(f"{name}: {subdir}/ missing")
        playbook = folder / "references" / "PLAYBOOK.md"
        if not playbook.is_file() or not playbook.read_text(encoding="utf-8").strip():
            errors.append(f"{name}: references/PLAYBOOK.md missing or empty")

    if not (ROOT / "tests" / "skill-scenarios.md").is_file():
        errors.append("tests/skill-scenarios.md missing")
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validation passed: {len(declared)} skills and required resources.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
