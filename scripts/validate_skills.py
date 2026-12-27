#!/usr/bin/env python3
"""Basic structural validator for NEXUS Agent Skills."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
errors = []
count = 0

for skill_dir in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
    count += 1
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.exists():
        errors.append(f"{skill_dir.name}: missing SKILL.md")
        continue
    content = skill_file.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append(f"{skill_dir.name}: YAML frontmatter must start at line 1")
        continue
    parts = content.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{skill_dir.name}: frontmatter closing delimiter missing")
        continue
    front = parts[1]
    name_match = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", front)
    desc_match = re.search(r"(?m)^description:\s*(.+)$", front)
    if not name_match:
        errors.append(f"{skill_dir.name}: missing/invalid name")
    elif name_match.group(1) != skill_dir.name:
        errors.append(f"{skill_dir.name}: name does not match folder")
    if not desc_match or not desc_match.group(1).strip():
        errors.append(f"{skill_dir.name}: missing description")
    for folder in ("references", "scripts", "assets"):
        if not (skill_dir / folder).is_dir():
            errors.append(f"{skill_dir.name}: missing {folder}/ directory")

print(f"Checked {count} skill folder(s).")
if errors:
    print("Validation errors:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print("All basic structure checks passed.")
