from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Callable


ProgressCallback = Callable[[str, str, str], None]


def console_progress(target: str = "") -> ProgressCallback:
    def emit(stage: str, status: str, message: str) -> None:
        prefix = f"[{target}] " if target else ""
        print(f"{datetime.now().strftime('%H:%M:%S')} {prefix}{stage}:{status} {message}", flush=True)

    return emit


class FileProgress:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def __call__(self, stage: str, status: str, message: str) -> None:
        line = f"{datetime.now().isoformat(timespec='seconds')} {stage}:{status} {message}\n"
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(line)
