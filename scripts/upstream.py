"""Report vendored and listed skills whose upstream folder changed since the pinned commit.

Usage: python scripts/upstream.py [--report PATH]
Exit codes: 0 (report printed), 3 rate limited. It never edits sources.toml.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from pathlib import Path
from typing import Any

from common import ROOT, load_sources

Fetch = Callable[[str], tuple[int, Any]]


class RateLimitedError(Exception):
    pass


def api_fetch(path: str) -> tuple[int, Any]:
    headers = {"User-Agent": "gemini-cli-skills-upstream", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(f"https://api.github.com{path}", headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as exc:
        if exc.code == 429 or (exc.code == 403 and exc.headers.get("X-RateLimit-Remaining") == "0"):
            raise RateLimitedError(path) from exc
        return exc.code, {}
    except (urllib.error.URLError, TimeoutError) as exc:
        raise RateLimitedError(f"network error for {path}: {exc}") from exc


def check_entry(skill: dict[str, Any], fetch: Fetch) -> dict[str, Any] | None:
    """Return a change record, or None when the folder is unchanged since the pinned commit."""
    status, data = fetch(f"/repos/{skill['repo']}/compare/{skill['sha']}...HEAD")
    if status == 404:
        return {"name": skill["name"], "problem": "pinned commit or repository not found"}
    if status != 200:
        return {"name": skill["name"], "problem": f"unexpected HTTP {status}"}
    prefix = f"{skill['path']}/"
    changed = [
        f["filename"] for f in data.get("files", []) if str(f["filename"]).startswith(prefix)
    ]
    if not changed:
        return None
    head = str(data.get("commits", [{}])[-1].get("sha", "HEAD"))
    return {"name": skill["name"], "repo": skill["repo"], "files": len(changed), "head": head}


def build_report(changes: list[dict[str, Any]], total: int) -> str:
    if not changes:
        return f"All {total} pinned skills are up to date with upstream.\n"
    lines = ["Upstream updates:", ""]
    for c in changes:
        if "problem" in c:
            lines.append(f"- {c['name']}: {c['problem']}")
        else:
            lines.append(
                f"- {c['name']} ({c['repo']}): {c['files']} file(s) changed upstream; "
                f"latest {c['head'][:7]}"
            )
    return "\n".join(lines) + "\n"


def main(argv: list[str], root: Path = ROOT, fetch: Fetch = api_fetch) -> int:
    entries = [s for s in load_sources(root) if s["mode"] in ("vendor", "link")]
    try:
        changes = [c for s in entries if (c := check_entry(s, fetch))]
    except RateLimitedError as exc:
        print(f"rate limited or offline ({exc}); no report written", file=sys.stderr)
        return 3
    text = build_report(changes, len(entries))
    print(text, end="")
    if "--report" in argv:
        Path(argv[argv.index("--report") + 1]).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
