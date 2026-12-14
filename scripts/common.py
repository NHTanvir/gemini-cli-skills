"""Shared loading, parsing and install-line helpers for the scripts in this folder."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
MODES = ("own", "vendor", "link")
PERMISSIVE = ("MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "CC-BY-4.0")
CLAUDE_ONLY_KEYS = (
    "context",
    "agent",
    "hooks",
    "disable-model-invocation",
    "user-invocable",
    "argument-hint",
    "model",
)
SHA = re.compile(r"^[0-9a-f]{40}$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")


def load_sources(root: Path = ROOT) -> list[dict[str, Any]]:
    data = tomllib.loads((root / "data" / "sources.toml").read_text(encoding="utf-8"))
    return list(data.get("skill", []))


def load_categories(root: Path = ROOT) -> list[dict[str, Any]]:
    data = tomllib.loads((root / "data" / "categories.toml").read_text(encoding="utf-8"))
    return list(data["category"])


def parse_frontmatter(text: str) -> dict[str, Any] | None:
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.DOTALL)
    if not match:
        return None
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return None
    return data if isinstance(data, dict) else None


def upstream_url(skill: dict[str, Any]) -> str:
    return f"https://github.com/{skill['repo']}/tree/{skill['sha']}/{skill['path']}"


def install_line(skill: dict[str, Any]) -> str:
    """A single-skill repo installs with gemini; a repo with many skills uses the skills CLI."""
    repo = skill["repo"]
    if not skill.get("path"):
        return f"gemini skills install https://github.com/{repo}.git --scope user"
    return f"npx skills add {repo} --skill {skill['name']} -a gemini-cli -g"
