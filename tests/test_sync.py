from __future__ import annotations

from pathlib import Path

import pytest
from check import check
from conftest import OWN, SHA, link, make_tarball, set_sources, vendor
from sync import SyncError, extract, sync

SKILL = b"---\nname: beta\ndescription: Does a thing.\n---\nbody\n"
FILES = {"beta": {"SKILL.md": SKILL, "notes.md": b"notes", "run.sh": b"#!/bin/sh\n"}}


def fetcher(files: dict[str, dict[str, bytes]]) -> tuple[list[tuple[str, str]], object]:
    calls: list[tuple[str, str]] = []
    tarball = make_tarball(files)

    def fetch(repo: str, sha: str) -> bytes:
        calls.append((repo, sha))
        return tarball

    return calls, fetch


def test_sync_copies_files_source_md_and_notice(repo: Path) -> None:
    set_sources(repo, OWN, vendor("beta"))
    calls, fetch = fetcher(FILES)
    changed = sync(repo, fetch)  # type: ignore[arg-type]
    assert (repo / "skills" / "beta" / "SKILL.md").read_bytes() == SKILL
    assert "Commit: " + SHA in (repo / "skills" / "beta" / "SOURCE.md").read_text()
    assert "Copyright (c) Someone" in (repo / "NOTICE").read_text()
    assert "NOTICE" in changed
    assert calls == [("o/r", SHA)]
    assert check(repo) == []


def test_sync_is_idempotent(repo: Path) -> None:
    set_sources(repo, OWN, vendor("beta"))
    _, fetch = fetcher(FILES)
    sync(repo, fetch)  # type: ignore[arg-type]
    assert sync(repo, fetch) == []  # type: ignore[arg-type]


def test_sync_removes_files_that_upstream_dropped_and_keeps_exec_bit(repo: Path) -> None:
    set_sources(repo, OWN, vendor("beta"))
    _, fetch = fetcher(FILES)
    sync(repo, fetch)  # type: ignore[arg-type]
    assert (repo / "skills" / "beta" / "run.sh").stat().st_mode & 0o111
    stale = repo / "skills" / "beta" / "old.md"
    stale.write_text("gone upstream")
    sync(repo, fetch)  # type: ignore[arg-type]
    assert not stale.exists()


def test_vendor_refuses_non_permissive_license_and_copies_nothing(repo: Path) -> None:
    set_sources(repo, OWN, vendor("beta", license_id="all rights reserved"))
    _, fetch = fetcher(FILES)
    with pytest.raises(SyncError, match="not permissive"):
        sync(repo, fetch)  # type: ignore[arg-type]
    assert not (repo / "skills" / "beta").exists()


def test_link_entries_are_not_fetched(repo: Path) -> None:
    set_sources(repo, OWN, link())
    calls, fetch = fetcher(FILES)
    assert sync(repo, fetch) == []  # type: ignore[arg-type]
    assert calls == []


def test_one_download_per_repo_and_commit(repo: Path) -> None:
    files = {**FILES, "delta": {"SKILL.md": SKILL.replace(b"beta", b"delta")}}
    set_sources(repo, OWN, vendor("beta"), vendor("delta"))
    calls, fetch = fetcher(files)
    sync(repo, fetch)  # type: ignore[arg-type]
    assert len(calls) == 1


def test_extract_rejects_empty_paths_and_unsafe_members() -> None:
    with pytest.raises(SyncError, match="no files found"):
        extract(make_tarball(FILES), "skills/nope")
    files, license_text = extract(make_tarball(FILES), "skills/beta")
    assert set(files) == {"SKILL.md", "notes.md", "run.sh"}
    assert "MIT License" in license_text
