"""End-to-end tests for the command-line interface."""

from pathlib import Path

import pytest

from repoguard.cli import main


def test_cli_text_output_and_fail_threshold(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    monkeypatch.setattr("sys.argv", ["repoguard", str(tmp_path), "--fail-under", "1"])
    assert main() == 1
    captured = capsys.readouterr()
    assert "Health score: 0/100 (0%)" in captured.out
    assert captured.err == ""


def test_cli_writes_json_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    destination = tmp_path / "report.json"
    monkeypatch.setattr(
        "sys.argv", ["repoguard", str(tmp_path), "--format", "json", "--output", str(destination)]
    )
    assert main() == 0
    captured = capsys.readouterr()
    assert captured.out == ""
    assert '"schema_version": 1' in destination.read_text(encoding="utf-8")


def test_cli_rejects_invalid_threshold(monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    monkeypatch.setattr("sys.argv", ["repoguard", ".", "--fail-under", "101"])
    assert main() == 2
    assert "between 0 and 100" in capsys.readouterr().err


def test_cli_reports_output_write_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    destination = tmp_path / "missing-parent" / "report.md"
    monkeypatch.setattr(
        "sys.argv", ["repoguard", str(tmp_path), "--output", str(destination)]
    )
    assert main() == 2
    assert "could not write report" in capsys.readouterr().err
