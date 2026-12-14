"""Check the extension: layout, frontmatter, licenses, provenance and manifest.

Usage: python scripts/check.py        Exit 1 and print each problem if any fail.
"""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path
from typing import Any

from common import (
    CLAUDE_ONLY_KEYS,
    MODES,
    PERMISSIVE,
    ROOT,
    SEMVER,
    SHA,
    load_categories,
    load_sources,
    parse_frontmatter,
)

NAME = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
MAX_DESCRIPTION = 1024
COMMON = ("name", "mode", "category")
REQUIRED = {
    "own": (*COMMON, "license"),
    "vendor": (*COMMON, "repo", "path", "sha", "license", "vendored"),
    "link": (*COMMON, "repo", "path", "sha", "blurb"),
}


def check_sources(root: Path) -> list[str]:
    categories = {str(c["id"]) for c in load_categories(root)}
    try:
        sources = load_sources(root)
    except tomllib.TOMLDecodeError as exc:
        return [f"data/sources.toml: invalid TOML: {exc}"]
    problems: list[str] = []
    names: set[str] = set()
    for skill in sources:
        label = str(skill.get("name", "?"))
        mode = skill.get("mode")
        if mode not in MODES:
            problems.append(f"{label}: mode must be one of {', '.join(MODES)}")
            continue
        problems += [
            f"{label}: missing required field '{k}'" for k in REQUIRED[mode] if k not in skill
        ]
        if "name" in skill:
            if not NAME.match(label):
                problems.append(f"{label}: name must be lowercase kebab-case")
            if label in names:
                problems.append(f"{label}: duplicate skill name")
            names.add(label)
        if skill.get("category") not in categories:
            problems.append(f"{label}: unknown category '{skill.get('category')}'")
        if "sha" in skill and not SHA.match(str(skill["sha"])):
            problems.append(f"{label}: sha must be a 40-character commit hash")
        if mode == "vendor" and skill.get("license") not in PERMISSIVE:
            problems.append(
                f"{label}: license '{skill.get('license')}' is not permissive; "
                f"it may only be a link (allowed: {', '.join(PERMISSIVE)})"
            )
    return problems


def check_skill_folder(folder: Path) -> list[str]:
    name = folder.name
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return [f"skills/{name}: no SKILL.md"]
    problems = [
        f"skills/{name}: nested {nested.relative_to(folder)}; "
        "Gemini CLI only finds skills/<name>/SKILL.md"
        for nested in sorted(folder.rglob("SKILL.md"))
        if nested != skill_md
    ]
    meta: dict[str, Any] | None = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    if meta is None:
        return [*problems, f"skills/{name}: SKILL.md has no valid frontmatter"]
    if meta.get("name") != name:
        problems.append(f"skills/{name}: name '{meta.get('name')}' must equal the folder name")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append(f"skills/{name}: description is required")
    elif len(description) > MAX_DESCRIPTION:
        problems.append(
            f"skills/{name}: description is {len(description)} characters; limit {MAX_DESCRIPTION}"
        )
    bad = [k for k in CLAUDE_ONLY_KEYS if k in meta]
    if bad:
        problems.append(f"skills/{name}: Claude-only frontmatter key(s): {', '.join(bad)}")
    return problems


def check_layout(root: Path) -> list[str]:
    skills = root / "skills"
    sources = {str(s.get("name")): s for s in load_sources(root)}
    problems: list[str] = []
    folders = sorted(p for p in skills.iterdir() if p.is_dir()) if skills.is_dir() else []
    for stray in sorted(p for p in skills.iterdir() if p.is_file()) if skills.is_dir() else []:
        problems.append(f"skills/{stray.name}: loose file; skills must be folders")
    for folder in folders:
        problems += check_skill_folder(folder)
        entry = sources.get(folder.name)
        if entry is None:
            problems.append(f"skills/{folder.name}: no entry in data/sources.toml")
        elif entry.get("mode") == "link":
            problems.append(f"skills/{folder.name}: is a link entry, so it must not be copied in")
        elif entry.get("mode") == "vendor":
            problems += check_vendor(root, folder, entry)
    present = {f.name for f in folders}
    for name, entry in sources.items():
        if entry.get("mode") in ("own", "vendor") and name not in present:
            problems.append(f"{name}: listed as {entry['mode']} but skills/{name} is missing")
    return problems


def check_vendor(root: Path, folder: Path, entry: dict[str, Any]) -> list[str]:
    source = folder / "SOURCE.md"
    if not source.is_file():
        return [f"skills/{folder.name}: vendored skill has no SOURCE.md"]
    text = source.read_text(encoding="utf-8")
    problems = []
    if str(entry.get("sha")) not in text:
        problems.append(
            f"skills/{folder.name}: SOURCE.md does not record the commit {entry.get('sha')}"
        )
    if f"License: {entry.get('license')}" not in text:
        problems.append(
            f"skills/{folder.name}: SOURCE.md does not record the license {entry.get('license')}"
        )
    notice = root / "NOTICE"
    if not notice.is_file() or str(entry.get("repo")) not in notice.read_text(encoding="utf-8"):
        problems.append(f"NOTICE: no attribution for {entry.get('repo')}")
    return problems


def check_manifest(root: Path) -> list[str]:
    path = root / "gemini-extension.json"
    if not path.is_file():
        return ["gemini-extension.json: missing"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"gemini-extension.json: invalid JSON: {exc}"]
    problems = []
    if data.get("name") != "gemini-cli-skills":
        problems.append("gemini-extension.json: name must be 'gemini-cli-skills'")
    if not SEMVER.match(str(data.get("version", ""))):
        problems.append("gemini-extension.json: version must be semver (for example 0.1.0)")
    return problems


def check(root: Path = ROOT) -> list[str]:
    problems = check_sources(root)
    if problems and any("invalid TOML" in p for p in problems):
        return problems
    return problems + check_layout(root) + check_manifest(root)


def main() -> int:
    problems = check()
    for problem in problems:
        print(problem)
    print(f"{len(load_sources())} entries checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
