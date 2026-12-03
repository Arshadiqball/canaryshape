"""adaptershelf — a local shelf of adapters and the tasks they won."""
from __future__ import annotations

from pathlib import Path


def register(root: Path, name: str, task: str, canary: str) -> Path:
    if not name.strip() or not task.strip() or not canary.strip():
        raise ValueError("name, task, and canary required")
    if any(char in name for char in "/\\ "):
        raise ValueError("name must be a single path segment")
    folder = root / name.strip()
    if folder.exists():
        raise FileExistsError(name)
    folder.mkdir(parents=True)
    (folder / "card.md").write_text(f"task: {task.strip()}\ncanary: {canary.strip()}\n", encoding="utf-8")
    return folder


def test_command(root: Path, name: str) -> list[str]:
    card = root / name / "card.md"
    if not card.exists():
        raise FileNotFoundError(name)
    return ["check-canary", name]
