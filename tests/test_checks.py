from pathlib import Path

import pytest

from repoguard.checks import audit_repository
from repoguard.report import to_json, to_markdown


def test_empty_directory_scores_zero(tmp_path: Path) -> None:
    report = audit_repository(tmp_path)
    assert report["score"] == 0
    assert report["maximum_score"] == 100
    assert report["percentage"] == 0
    assert len(report["findings"]) == 10


def test_complete_directory_scores_one_hundred(tmp_path: Path) -> None:
    for name in ("README.md", "LICENSE", "tests", ".github/workflows", "CONTRIBUTING.md",
                 "SECURITY.md", "CODE_OF_CONDUCT.md", "CHANGELOG.md", ".gitignore", "examples"):
        target = tmp_path / name
        if name in {"tests", ".github/workflows", "examples"}:
            target.mkdir(parents=True)
        else:
            target.write_text("placeholder", encoding="utf-8")
    report = audit_repository(tmp_path)
    assert report["score"] == 100
    assert report["percentage"] == 100
    assert all(item["status"] == "pass" for item in report["findings"])


def test_missing_path_raises(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        audit_repository(tmp_path / "missing")


def test_json_and_markdown_renderers(tmp_path: Path) -> None:
    report = audit_repository(tmp_path)
    assert '"schema_version": 1' in to_json(report)
    markdown = to_markdown(report)
    assert "# RepoGuard report:" in markdown
    assert "Recommended next steps" in markdown


def test_directory_is_not_modified(tmp_path: Path) -> None:
    before = set(tmp_path.iterdir())
    audit_repository(tmp_path)
    assert set(tmp_path.iterdir()) == before
