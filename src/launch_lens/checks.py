from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Check:
    id: str
    title: str
    points: int
    passed: bool
    detail: str
    suggestion: str


def read_text_if_exists(path: Path) -> str:
    try:
        if path.exists() and path.is_file():
            return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""
    return ""


def has_any_file(root: Path, names: list[str]) -> bool:
    lowered = {name.lower() for name in names}
    for child in root.iterdir():
        if child.name.lower() in lowered and child.is_file():
            return True
    return False


def has_any_dir(root: Path, names: list[str]) -> bool:
    lowered = {name.lower() for name in names}
    for child in root.iterdir():
        if child.name.lower() in lowered and child.is_dir():
            return True
    return False


def contains_any(text: str, words: list[str]) -> bool:
    lower = text.lower()
    return any(word.lower() in lower for word in words)


def count_code_files(root: Path) -> int:
    ignored = {".git", ".venv", "venv", "node_modules", "dist", "build", "__pycache__"}
    suffixes = {".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".c", ".cpp", ".rb"}
    total = 0
    for path in root.rglob("*"):
        if any(part in ignored for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in suffixes:
            total += 1
    return total
