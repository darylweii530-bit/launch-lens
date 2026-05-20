from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .checks import Check, contains_any, count_code_files, has_any_dir, has_any_file, read_text_if_exists
from .profiles import profile_keywords, profile_must_have


@dataclass(frozen=True)
class ScanResult:
    path: Path
    profile: str
    score: int
    max_score: int
    status: str
    checks: list[Check]
    strong_signals: list[str]
    fixes: list[str]


def scan_repository(root: Path, profile: str = "cli") -> ScanResult:
    readme_path = _find_readme(root)
    readme = read_text_if_exists(readme_path) if readme_path else ""
    checks: list[Check] = []

    checks.append(Check(
        "readme",
        "README exists",
        15,
        bool(readme_path),
        "README file found." if readme_path else "No README file found.",
        "Add README.md with purpose, quick start, examples, and limitations.",
    ))
    checks.append(Check(
        "quickstart",
        "Quick start or installation instructions",
        12,
        contains_any(readme, ["quick start", "quickstart", "installation", "install", "getting started", "快速开始"]),
        "README includes setup-oriented wording." if readme else "README is missing or empty.",
        "Add a Quick start section with copy-pasteable install and run commands.",
    ))
    checks.append(Check(
        "usage",
        "Usage example",
        10,
        contains_any(readme, ["usage", "example", "python -m", "npm", "curl", "demo", "用法", "示例"]),
        "Usage/example signal found." if readme else "README is missing or empty.",
        "Show one realistic command or code snippet that users can run immediately.",
    ))
    checks.append(Check(
        "license",
        "License file",
        12,
        has_any_file(root, ["LICENSE", "LICENSE.md", "COPYING"]),
        "License file found." if has_any_file(root, ["LICENSE", "LICENSE.md", "COPYING"]) else "No license file found.",
        "Add an OSI-approved LICENSE file so users know how they can use the project.",
    ))
    checks.append(Check(
        "tests",
        "Tests or validation path",
        10,
        has_any_dir(root, ["tests", "test"]) or contains_any(readme, ["pytest", "npm test", "go test", "cargo test"]),
        "Test signal found.",
        "Add a tests directory or document a validation command.",
    ))
    checks.append(Check(
        "changelog",
        "Changelog or release notes",
        8,
        has_any_file(root, ["CHANGELOG.md", "RELEASE.md", "RELEASES.md"]) or contains_any(readme, ["changelog", "release notes"]),
        "Release note signal found.",
        "Add CHANGELOG.md or a Release notes section before launch.",
    ))
    checks.append(Check(
        "demo",
        "Demo, screenshot, or recording",
        8,
        contains_any(readme, ["screenshot", "demo", ".gif", "asciinema", "recording", "preview"]),
        "Demo media signal found." if readme else "README is missing or empty.",
        "Add a screenshot, terminal recording, GIF, or short demo section for shareability.",
    ))
    checks.append(Check(
        "security",
        "Security or limitation notes",
        8,
        has_any_file(root, ["SECURITY.md"]) or contains_any(readme, ["security", "disclaimer", "limitation", "limitations", "安全", "免责声明"]),
        "Security/limitation signal found.",
        "Add SECURITY.md or a short limitations/disclaimer section.",
    ))
    checks.append(Check(
        "metadata",
        "Project metadata",
        7,
        has_any_file(root, ["pyproject.toml", "package.json", "Cargo.toml", "go.mod", "setup.py"]),
        "Package metadata found.",
        "Add standard project metadata such as pyproject.toml, package.json, Cargo.toml, or go.mod.",
    ))
    keywords = profile_keywords(profile)
    checks.append(Check(
        "profile-fit",
        f"Profile-specific signals for {profile}",
        10,
        contains_any(readme, keywords),
        f"Looked for: {', '.join(keywords)}.",
        "For this profile, document: " + ", ".join(profile_must_have(profile)) + ".",
    ))

    max_score = sum(check.points for check in checks)
    score = sum(check.points for check in checks if check.passed)
    status = _status(score, max_score)
    strong = [check.title for check in checks if check.passed]
    fixes = [check.suggestion for check in checks if not check.passed]
    if count_code_files(root) == 0:
        fixes.append("Add source files or examples before announcing the repository.")

    return ScanResult(root, profile, score, max_score, status, checks, strong[:5], fixes[:6])


def _find_readme(root: Path) -> Path | None:
    for name in ["README.md", "README.rst", "README.txt", "readme.md"]:
        path = root / name
        if path.exists() and path.is_file():
            return path
    return None


def _status(score: int, max_score: int) -> str:
    ratio = score / max_score if max_score else 0
    if ratio >= 0.85:
        return "Launch ready"
    if ratio >= 0.65:
        return "Almost ready"
    if ratio >= 0.4:
        return "Needs polish"
    return "Not ready yet"
