from __future__ import annotations

from pathlib import Path

from launch_lens.__main__ import main
from launch_lens.scanner import scan_repository


def test_scan_repository_scores_basic_project(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text(
        "# Demo\n\n## Quick start\n\n```bash\npython -m demo\n```\n\nUsage example and demo screenshot.\n",
        encoding="utf-8",
    )
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    (tmp_path / "pyproject.toml").write_text("[project]\nname='demo'\n", encoding="utf-8")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_demo.py").write_text("def test_demo(): assert True\n", encoding="utf-8")

    result = scan_repository(tmp_path, "cli")

    assert result.score > 50
    assert result.max_score == 100
    assert result.status in {"Almost ready", "Launch ready", "Needs polish"}
    assert any(check.id == "readme" and check.passed for check in result.checks)


def test_cli_writes_report(tmp_path: Path, capsys) -> None:
    (tmp_path / "README.md").write_text("# Demo\n\nQuick start: python -m demo\n\nUsage example.\n", encoding="utf-8")
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    (tmp_path / "tests").mkdir()

    exit_code = main(["--path", str(tmp_path), "--profile", "cli", "--output", "launch-report.md", "--no-color"])

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "LaunchLens" in captured.out
    assert "Score:" in captured.out
    assert (tmp_path / "launch-report.md").exists()
    assert "# LaunchLens Report" in (tmp_path / "launch-report.md").read_text(encoding="utf-8")
