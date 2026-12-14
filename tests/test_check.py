from __future__ import annotations

import json
from pathlib import Path

from check import check
from common import ROOT
from conftest import GOOD, OWN, SHA, link, set_sources, vendor, write_skill


def test_good_repo_passes(repo: Path) -> None:
    assert check(repo) == []


def test_flat_layout_enforced(repo: Path) -> None:
    nested = repo / "skills" / "alpha" / "inner"
    nested.mkdir()
    (nested / "SKILL.md").write_text(GOOD.format(name="inner"))
    assert any("nested inner/SKILL.md" in p for p in check(repo))


def test_folder_without_skill_md_and_loose_files(repo: Path) -> None:
    (repo / "skills" / "empty").mkdir()
    (repo / "skills" / "notes.txt").write_text("x")
    problems = check(repo)
    assert any("skills/empty: no SKILL.md" in p for p in problems)
    assert any("loose file" in p for p in problems)


def test_name_matches_folder(repo: Path) -> None:
    write_skill(repo, "alpha", GOOD.format(name="other"))
    assert any("must equal the folder name" in p for p in check(repo))


def test_description_rules(repo: Path) -> None:
    write_skill(repo, "alpha", "---\nname: alpha\n---\nbody")
    assert any("description is required" in p for p in check(repo))
    write_skill(repo, "alpha", f"---\nname: alpha\ndescription: {'x' * 1025}\n---\nbody")
    assert any("1025 characters" in p for p in check(repo))
    write_skill(repo, "alpha", "no frontmatter")
    assert any("no valid frontmatter" in p for p in check(repo))


def test_claude_only_keys_flagged(repo: Path) -> None:
    for key in (
        "context",
        "agent",
        "hooks",
        "disable-model-invocation",
        "user-invocable",
        "argument-hint",
        "model",
    ):
        write_skill(repo, "alpha", f"---\nname: alpha\ndescription: d\n{key}: x\n---\nbody")
        assert any(f"Claude-only frontmatter key(s): {key}" in p for p in check(repo)), key


def test_duplicate_skill_names_rejected(repo: Path) -> None:
    set_sources(repo, OWN, OWN)
    assert any("duplicate skill name" in p for p in check(repo))


def test_vendor_refuses_non_permissive_license(repo: Path) -> None:
    set_sources(repo, OWN, vendor(license_id="all rights reserved"))
    assert any("not permissive" in p for p in check(repo))


def test_unknown_mode_category_and_sha(repo: Path) -> None:
    set_sources(repo, OWN.replace('"own"', '"copy"'))
    assert any("mode must be one of" in p for p in check(repo))
    set_sources(repo, OWN.replace("authoring", "vibes"))
    assert any("unknown category" in p for p in check(repo))
    set_sources(repo, OWN, link().replace(SHA, "main"))
    assert any("40-character commit hash" in p for p in check(repo))


def test_missing_required_fields(repo: Path) -> None:
    set_sources(repo, OWN, link().replace('blurb = "Does a linked thing."\n', ""))
    assert any("gamma: missing required field 'blurb'" in p for p in check(repo))


def test_link_entries_are_never_copied(repo: Path) -> None:
    set_sources(repo, OWN, link("gamma"))
    write_skill(repo, "gamma")
    assert any("link entry, so it must not be copied" in p for p in check(repo))


def test_source_md_has_sha_and_license(repo: Path) -> None:
    set_sources(repo, OWN, vendor("beta"))
    folder = write_skill(repo, "beta")
    (repo / "NOTICE").write_text("o/r\nMIT License")
    problems = check(repo)
    assert any("no SOURCE.md" in p for p in problems)
    (folder / "SOURCE.md").write_text("License: MIT\n")
    assert any("does not record the commit" in p for p in check(repo))
    (folder / "SOURCE.md").write_text(f"Commit: {SHA}\n")
    assert any("does not record the license" in p for p in check(repo))
    (folder / "SOURCE.md").write_text(f"Commit: {SHA}\nLicense: MIT\n")
    assert check(repo) == []
    (repo / "NOTICE").write_text("nothing")
    assert any("NOTICE: no attribution for o/r" in p for p in check(repo))


def test_orphan_and_missing_folders(repo: Path) -> None:
    write_skill(repo, "orphan")
    assert any("no entry in data/sources.toml" in p for p in check(repo))
    set_sources(repo, OWN, OWN.replace("alpha", "missing"))
    assert any("skills/missing is missing" in p for p in check(repo))


def test_extension_manifest_name_and_semver(repo: Path) -> None:
    path = repo / "gemini-extension.json"
    path.write_text(json.dumps({"name": "other", "version": "1"}))
    problems = check(repo)
    assert any("name must be 'gemini-cli-skills'" in p for p in problems)
    assert any("version must be semver" in p for p in problems)
    path.unlink()
    assert any("gemini-extension.json: missing" in p for p in check(repo))
    path.write_text("{oops")
    assert any("invalid JSON" in p for p in check(repo))


def test_invalid_toml_is_reported(repo: Path) -> None:
    (repo / "data" / "sources.toml").write_text("[[skill]\n")
    assert any("invalid TOML" in p for p in check(repo))


def test_real_extension_passes_the_check() -> None:
    assert check(ROOT) == []
