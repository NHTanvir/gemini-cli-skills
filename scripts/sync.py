"""Copy vendored skills from upstream at their pinned commit, write SOURCE.md and NOTICE.

Usage: python scripts/sync.py        Re-running changes nothing when upstream is unchanged.
A skill whose license is not permissive is refused: it stays a link and is never copied.
"""

from __future__ import annotations

import io
import shutil
import sys
import tarfile
import urllib.request
from collections.abc import Callable
from pathlib import Path, PurePosixPath
from typing import Any

from common import PERMISSIVE, ROOT, load_sources, upstream_url

Fetch = Callable[[str, str], bytes]
MAX_BYTES = 5_000_000


def codeload(repo: str, sha: str) -> bytes:
    url = f"https://codeload.github.com/{repo}/tar.gz/{sha}"
    request = urllib.request.Request(url, headers={"User-Agent": "gemini-cli-skills-sync"})
    with urllib.request.urlopen(request, timeout=60) as response:
        data: bytes = response.read()
        return data


class SyncError(Exception):
    pass


def extract(tarball: bytes, path: str) -> tuple[dict[str, tuple[bytes, bool]], str]:
    """Return ({relative file: (bytes, executable)}, upstream LICENSE text) for one folder."""
    files: dict[str, tuple[bytes, bool]] = {}
    license_text = ""
    total = 0
    with tarfile.open(fileobj=io.BytesIO(tarball), mode="r:gz") as archive:
        for member in archive.getmembers():
            parts = PurePosixPath(member.name).parts
            if len(parts) < 2 or ".." in parts or PurePosixPath(member.name).is_absolute():
                continue
            relative = "/".join(parts[1:])
            if not member.isfile():
                continue
            if len(parts) == 2 and parts[1].upper().startswith("LICENSE"):
                extracted = archive.extractfile(member)
                license_text = (
                    extracted.read().decode("utf-8", errors="replace") if extracted else ""
                )
                continue
            if relative == path or not relative.startswith(f"{path}/"):
                continue
            total += member.size
            if total > MAX_BYTES:
                raise SyncError(f"{path} is larger than {MAX_BYTES} bytes")
            extracted = archive.extractfile(member)
            if extracted is None:
                continue
            files[relative[len(path) + 1 :]] = (extracted.read(), bool(member.mode & 0o111))
    if not files:
        raise SyncError(f"no files found under {path}")
    return files, license_text


def source_md(skill: dict[str, Any]) -> str:
    return (
        f"# Source\n\n"
        f"- Upstream: {upstream_url(skill)}\n"
        f"- Repository: {skill['repo']}\n"
        f"- Path: {skill['path']}\n"
        f"- Commit: {skill['sha']}\n"
        f"- License: {skill['license']}\n"
        f"- Vendored: {skill['vendored']}\n\n"
        f"This folder is an unmodified copy. Do not edit it here; change the pinned commit in\n"
        f"data/sources.toml and run scripts/sync.py.\n"
    )


def notice(licenses: dict[str, str]) -> str:
    parts = ["Skills copied into skills/ come from these projects and keep their licenses.\n"]
    for repo, text in sorted(licenses.items()):
        parts.append(f"\n----\n{repo}\n----\n\n{text.strip()}\n")
    return "".join(parts)


def write_if_changed(
    path: Path, data: bytes, executable: bool, changed: list[str], root: Path
) -> None:
    if path.exists() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    if executable:
        path.chmod(path.stat().st_mode | 0o111)
    changed.append(str(path.relative_to(root)))


def sync(root: Path = ROOT, fetch: Fetch = codeload) -> list[str]:
    """Return the files written; raise SyncError for a refused or empty skill."""
    changed: list[str] = []
    cache: dict[tuple[str, str], bytes] = {}
    licenses: dict[str, str] = {}
    for skill in load_sources(root):
        if skill.get("mode") != "vendor":
            continue
        if skill.get("license") not in PERMISSIVE:
            raise SyncError(
                f"{skill['name']}: license '{skill.get('license')}' is not permissive; "
                "keep it as a link"
            )
        ident = (skill["repo"], skill["sha"])
        if ident not in cache:
            cache[ident] = fetch(*ident)
        files, license_text = extract(cache[ident], skill["path"])
        licenses.setdefault(skill["repo"], license_text)
        target = root / "skills" / skill["name"]
        wanted = {**files, "SOURCE.md": (source_md(skill).encode(), False)}
        if target.exists():
            for old in sorted(target.rglob("*"), reverse=True):
                relative = old.relative_to(target).as_posix()
                if old.is_file() and relative not in wanted:
                    old.unlink()
                    changed.append(str(old.relative_to(root)))
                elif old.is_dir() and not any(old.iterdir()):
                    shutil.rmtree(old)
        for relative, (data, executable) in wanted.items():
            write_if_changed(target / relative, data, executable, changed, root)
    if licenses:
        write_if_changed(root / "NOTICE", notice(licenses).encode(), False, changed, root)
    return changed


def main() -> int:
    try:
        changed = sync()
    except (SyncError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    for name in changed:
        print(f"wrote {name}")
    print(f"{len(changed)} files changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
