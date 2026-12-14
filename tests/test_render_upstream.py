from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from common import ROOT, install_line, load_sources, upstream_url
from conftest import OWN, SHA, api, link, set_sources, vendor, write_skill
from render import first_sentence, main, render_readme
from upstream import RateLimitedError, build_report, check_entry
from upstream import main as upstream_main


def test_install_line_single_vs_multi_skill_repo() -> None:
    single = {"name": "translate-book", "repo": "deusyu/translate-book", "path": ""}
    multi = {"name": "pdf", "repo": "openai/skills", "path": "skills/.curated/pdf"}
    assert (
        install_line(single)
        == "gemini skills install https://github.com/deusyu/translate-book.git --scope user"
    )
    assert install_line(multi) == "npx skills add openai/skills --skill pdf -a gemini-cli -g"


def test_upstream_url_is_pinned() -> None:
    skill = {"repo": "o/r", "sha": SHA, "path": "skills/x"}
    assert upstream_url(skill) == f"https://github.com/o/r/tree/{SHA}/skills/x"


def test_first_sentence() -> None:
    assert first_sentence("Does a thing.  And more. Even more.") == "Does a thing."
    assert first_sentence("No period here") == "No period here"


def test_readme_render_drift_detected(repo: Path) -> None:
    assert main([], repo) == 0
    assert main(["--check"], repo) == 0
    write_skill(repo, "alpha", "---\nname: alpha\ndescription: A different summary.\n---\nbody")
    assert main(["--check"], repo) == 1


def test_readme_lists_bundled_and_linked(repo: Path) -> None:
    set_sources(repo, OWN, vendor("beta"), link())
    write_skill(repo, "beta")
    text = render_readme(load_sources(repo), repo)
    assert "**2 bundled skills** and **1 listed skills**" in text
    assert "[`alpha`](skills/alpha/SKILL.md)" in text and "written here" in text
    assert f"[o/r](https://github.com/o/r/tree/{SHA}/skills/beta)" in text
    assert "`npx skills add x/y --skill gamma -a gemini-cli -g`" in text


def test_committed_readme_is_current() -> None:
    assert main(["--check"]) == 0
    assert len(load_sources(ROOT)) == 42


def changed(*files: str) -> tuple[int, Any]:
    return 200, {"files": [{"filename": f} for f in files], "commits": [{"sha": "b" * 40}]}


def test_upstream_report_lists_new_sha() -> None:
    skill = {"name": "beta", "repo": "o/r", "sha": SHA, "path": "skills/beta"}
    record = check_entry(skill, api(compare=changed("skills/beta/SKILL.md", "README.md")))
    assert record == {"name": "beta", "repo": "o/r", "files": 1, "head": "b" * 40}
    assert "beta (o/r): 1 file(s) changed upstream; latest bbbbbbb" in build_report(
        [record or {}], 1
    )


def test_unchanged_folder_and_other_paths_are_ignored() -> None:
    skill = {"name": "beta", "repo": "o/r", "sha": SHA, "path": "skills/beta"}
    assert check_entry(skill, api(compare=changed("skills/other/SKILL.md"))) is None
    assert check_entry(skill, api(compare=changed("skills/beta-two/SKILL.md"))) is None
    assert build_report([], 3) == "All 3 pinned skills are up to date with upstream.\n"


def test_missing_commit_and_odd_status() -> None:
    skill = {"name": "beta", "repo": "o/r", "sha": SHA, "path": "skills/beta"}
    assert check_entry(skill, api(compare=(404, {})))["problem"].startswith("pinned commit")  # type: ignore[index]
    assert "HTTP 500" in check_entry(skill, api(compare=(500, {})))["problem"]  # type: ignore[index]


def test_upstream_rate_limit_exits_3(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    set_sources(repo, OWN, vendor("beta"))

    def limited(path: str) -> tuple[int, Any]:
        raise RateLimitedError(path)

    assert upstream_main([], repo, limited) == 3
    assert "no report written" in capsys.readouterr().err


def test_upstream_main_writes_report(repo: Path) -> None:
    set_sources(repo, OWN, vendor("beta"))
    report = repo / "report.md"
    assert (
        upstream_main(["--report", str(report)], repo, api(compare=changed("skills/beta/x.md")))
        == 0
    )
    assert "- beta (o/r)" in report.read_text()
