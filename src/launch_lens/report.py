from __future__ import annotations

from .scanner import ScanResult


class Color:
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    RED = "\033[31m"
    CYAN = "\033[36m"
    BOLD = "\033[1m"
    RESET = "\033[0m"


def _paint(text: str, code: str, enabled: bool) -> str:
    if not enabled:
        return text
    return f"{code}{text}{Color.RESET}"


def render_terminal(result: ScanResult, color: bool = True) -> str:
    ratio = result.score / result.max_score if result.max_score else 0
    if ratio >= 0.85:
        score_color = Color.GREEN
    elif ratio >= 0.65:
        score_color = Color.YELLOW
    else:
        score_color = Color.RED

    lines = [
        _paint("LaunchLens: repository launch readiness", Color.BOLD, color),
        f"Profile: {_paint(result.profile, Color.CYAN, color)}",
        f"Score: {_paint(str(result.score) + '/' + str(result.max_score), score_color, color)}",
        f"Status: {_paint(result.status, score_color, color)}",
        "",
        _paint("Strong signals", Color.GREEN, color),
    ]
    if result.strong_signals:
        lines.extend(f"- {item}" for item in result.strong_signals)
    else:
        lines.append("- No strong signals yet")

    lines.extend(["", _paint("Fix next", Color.YELLOW, color)])
    if result.fixes:
        lines.extend(f"- {item}" for item in result.fixes)
    else:
        lines.append("- No critical fixes found. Consider adding more examples and launch screenshots.")
    return "\n".join(lines)


def render_markdown(result: ScanResult) -> str:
    lines = [
        "# LaunchLens Report",
        "",
        f"Repository: `{result.path}`",
        f"Profile: `{result.profile}`",
        f"Score: **{result.score}/{result.max_score}**",
        f"Status: **{result.status}**",
        "",
        "## Checklist",
        "",
    ]
    for check in result.checks:
        mark = "x" if check.passed else " "
        lines.append(f"- [{mark}] **{check.title}** ({check.points} pts) - {check.detail}")

    lines.extend(["", "## Strong signals", ""])
    if result.strong_signals:
        lines.extend(f"- {item}" for item in result.strong_signals)
    else:
        lines.append("- No strong signals yet.")

    lines.extend(["", "## Fix next", ""])
    if result.fixes:
        lines.extend(f"- {item}" for item in result.fixes)
    else:
        lines.append("- No critical fixes found.")

    lines.extend([
        "",
        "## Notes",
        "",
        "This report was generated locally by LaunchLens. No source code was uploaded.",
        "",
    ])
    return "\n".join(lines)
