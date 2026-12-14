"""Generate README.md from data/sources.toml and the bundled skills. Output is deterministic.

Usage: python scripts/render.py          (write README.md)
       python scripts/render.py --check  (exit 1 if README.md is out of date)
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

from common import (
    ROOT,
    install_line,
    load_categories,
    load_sources,
    parse_frontmatter,
    upstream_url,
)


def first_sentence(text: str) -> str:
    text = " ".join(text.split())
    match = re.match(r"^(.*?[.!?])(?:\s|$)", text)
    return match.group(1) if match else text


def bundled_summary(root: Path, name: str) -> str:
    meta = (
        parse_frontmatter((root / "skills" / name / "SKILL.md").read_text(encoding="utf-8")) or {}
    )
    return first_sentence(str(meta.get("description", "")))


def _rows(header: list[str], rows: list[list[str]]) -> list[str]:
    lines = [f"| {' | '.join(header)} |", f"|{'|'.join('---' for _ in header)}|"]
    return lines + [f"| {' | '.join(r)} |" for r in rows]


def render_readme(sources: list[dict[str, Any]], root: Path = ROOT) -> str:
    head = (root / "data" / "readme_head.md").read_text(encoding="utf-8").strip()
    tail = (root / "data" / "readme_tail.md").read_text(encoding="utf-8").strip()
    categories = load_categories(root)
    bundled = [s for s in sources if s["mode"] in ("own", "vendor")]
    linked = [s for s in sources if s["mode"] == "link"]
    out = [head, "", f"**{len(bundled)} bundled skills** and **{len(linked)} listed skills**.", ""]
    out += [
        "## Bundled skills",
        "",
        "Installed with the extension, in `skills/<name>/SKILL.md`.",
        "",
    ]
    for category in categories:
        members = sorted(
            (s for s in bundled if s["category"] == category["id"]), key=lambda s: s["name"]
        )
        if not members:
            continue
        rows = []
        for skill in members:
            origin = (
                "written here"
                if skill["mode"] == "own"
                else f"[{skill['repo']}]({upstream_url(skill)})"
            )
            summary = bundled_summary(root, skill["name"])
            rows.append(
                [
                    f"[`{skill['name']}`](skills/{skill['name']}/SKILL.md)",
                    summary,
                    origin,
                    skill["license"],
                ]
            )
        out += [f"### {category['title']}", "", str(category["intro"]), ""]
        out += _rows(["Skill", "What it does", "Source", "License"], rows) + [""]
    out += [
        "## Listed skills",
        "",
        "Not copied here. Install the ones you want with the line shown.",
        "",
    ]
    for category in categories:
        members = sorted(
            (s for s in linked if s["category"] == category["id"]), key=lambda s: s["name"]
        )
        if not members:
            continue
        rows = [
            [
                f"[`{s['name']}`]({upstream_url(s)})",
                str(s["blurb"]),
                f"`{install_line(s)}`",
            ]
            for s in members
        ]
        out += (
            [f"### {category['title']}", ""]
            + _rows(["Skill", "What it does", "Install"], rows)
            + [""]
        )
    out += [tail, ""]
    return "\n".join(out)


def main(argv: list[str], root: Path = ROOT) -> int:
    text = render_readme(load_sources(root), root)
    path = root / "README.md"
    if "--check" in argv:
        same = path.exists() and path.read_text(encoding="utf-8") == text
        if not same:
            print("out of date: README.md")
        return 0 if same else 1
    path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
