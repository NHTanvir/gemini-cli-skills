from __future__ import annotations

import io
import json
import shutil
import tarfile
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parent.parent
SHA = "a" * 40

GOOD = "---\nname: {name}\ndescription: Does a thing. Use when asked.\n---\n# {name}\n"

OWN = """[[skill]]
name = "alpha"
mode = "own"
license = "MIT"
category = "authoring"
"""


def vendor(name: str = "beta", license_id: str = "MIT", sha: str = SHA) -> str:
    return (
        f'[[skill]]\nname = "{name}"\nmode = "vendor"\nrepo = "o/r"\npath = "skills/{name}"\n'
        f'sha = "{sha}"\nlicense = "{license_id}"\nvendored = "2026-12-14"\ncategory = "process"\n'
    )


def link(name: str = "gamma") -> str:
    return (
        f'[[skill]]\nname = "{name}"\nmode = "link"\nrepo = "x/y"\npath = "skills/{name}"\n'
        f'sha = "{SHA}"\ncategory = "documents"\nblurb = "Does a linked thing."\n'
    )


def make_tarball(
    skills: dict[str, dict[str, bytes]], license_text: str = "MIT License\n\nCopyright (c) Someone"
) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:

        def add(path: str, data: bytes, mode: int = 0o644) -> None:
            info = tarfile.TarInfo(f"o-r-{SHA[:7]}/{path}")
            info.size = len(data)
            info.mode = mode
            archive.addfile(info, io.BytesIO(data))

        add("LICENSE", license_text.encode())
        for name, files in skills.items():
            for rel, data in files.items():
                add(f"skills/{name}/{rel}", data, 0o755 if rel.endswith(".sh") else 0o644)
    return buffer.getvalue()


def write_skill(root: Path, name: str, text: str | None = None) -> Path:
    folder = root / "skills" / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(text if text is not None else GOOD.format(name=name))
    return folder


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    (tmp_path / "data").mkdir()
    (tmp_path / "skills").mkdir()
    for name in ("categories.toml", "readme_head.md", "readme_tail.md"):
        shutil.copy(ROOT / "data" / name, tmp_path / "data" / name)
    (tmp_path / "data" / "sources.toml").write_text(OWN)
    (tmp_path / "gemini-extension.json").write_text(
        json.dumps({"name": "gemini-cli-skills", "version": "0.1.0"})
    )
    write_skill(tmp_path, "alpha")
    return tmp_path


def set_sources(repo: Path, *blocks: str) -> None:
    (repo / "data" / "sources.toml").write_text("\n".join(blocks))


def api(**responses: Any) -> Any:
    def fetch(path: str) -> tuple[int, Any]:
        for fragment, answer in responses.items():
            if fragment.replace("__", "/") in path:
                return answer  # type: ignore[no-any-return]
        return 404, {}

    return fetch
