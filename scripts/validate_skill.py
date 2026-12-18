"""Validate the publishable skill package using only the Python standard library."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


REQUIRED_SHOT_FIELDS = {
    "shot_id",
    "purpose",
    "framing",
    "lens_mm_full_frame",
    "lighting",
    "movement",
    "rationale",
    "confidence",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def validate(root: Path) -> None:
    skill = root / "SKILL.md"
    if not skill.exists():
        fail("SKILL.md is missing")
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    frontmatter = text.split("---\n", 2)
    if len(frontmatter) < 3:
        fail("SKILL.md frontmatter is not closed")
    header = frontmatter[1]
    name = re.search(r"^name:\s*([^\n]+)$", header, re.MULTILINE)
    description = re.search(r"^description:\s*([^\n]+)$", header, re.MULTILINE)
    if not name or not re.fullmatch(r"[a-z0-9-]{1,63}", name.group(1).strip()):
        fail("frontmatter name must be lowercase kebab-case and <= 63 characters")
    if not description or len(description.group(1).strip()) < 40:
        fail("frontmatter description is missing or too short")
    for phrase in ("literal", "subtext", "镜头", "不确定"):
        if phrase.lower() not in text.lower():
            fail(f"SKILL.md does not mention required concept: {phrase}")

    for relative in ("references/shot-language.md", "references/workflow.md", "references/output-schema.md"):
        if not (root / relative).exists():
            fail(f"missing reference: {relative}")

    examples = sorted((root / "examples").glob("*.json"))
    if not examples:
        fail("at least one JSON example is required")
    for path in examples:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            fail(f"invalid JSON in {path}: {exc}")
        if not isinstance(data.get("shots"), list) or not data["shots"]:
            fail(f"{path} must contain a non-empty shots array")
        for index, shot in enumerate(data["shots"], start=1):
            missing = REQUIRED_SHOT_FIELDS.difference(shot)
            if missing:
                fail(f"{path} shot {index} is missing {sorted(missing)}")

    print(f"OK: {root.name} skill package is structurally valid")


if __name__ == "__main__":
    validate(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).parents[1])
