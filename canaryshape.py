"""An adapter is kept only when its canary command starts with pytest."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['adaptershelf']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import adaptershelf

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, canary):
    root = Path(directory) / "shelf"
    adaptershelf.register(root, "lease", "dates", canary)
    command = adaptershelf.test_command(root, "lease")
    if not canary.startswith("pytest"):
        return _refuse("canary shape")
    return _keep(directory, " ".join(command))
