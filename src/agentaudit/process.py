from __future__ import annotations

import os
import signal
import subprocess
import threading
from pathlib import Path
from typing import Mapping, Sequence


def run_managed_process(
    command: Sequence[str],
    timeout_seconds: int,
    *,
    env: Mapping[str, str] | None = None,
    cwd: Path | str | None = None,
) -> subprocess.CompletedProcess[str]:
    """Run a command in its own process group and always reap descendants."""
    popen_kwargs: dict[str, object] = {}
    if os.name == "nt":
        popen_kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        popen_kwargs["start_new_session"] = True

    try:
        process = subprocess.Popen(
            list(command),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=dict(env) if env is not None else None,
            cwd=str(cwd) if cwd is not None else None,
            **popen_kwargs,
        )
    except (FileNotFoundError, OSError) as exc:
        return subprocess.CompletedProcess(list(command), 127, "", str(exc))

    communication = _Communication(process)
    communication.start()
    try:
        if not communication.wait(timeout_seconds):
            raise subprocess.TimeoutExpired(list(command), timeout_seconds)
        stdout, stderr = communication.result()
        return subprocess.CompletedProcess(list(command), process.returncode, stdout, stderr)
    except subprocess.TimeoutExpired as exc:
        _terminate_process_tree(process)
        if not communication.wait(2):
            # Do not close a pipe while communicate() owns its buffered-reader
            # lock: close() itself can block until a detached child exits.
            # The reader is daemonized and will release resources at EOF.
            pass
        stdout, stderr = communication.result()
        message = f"Command timed out after {timeout_seconds}s: {' '.join(command)}"
        return subprocess.CompletedProcess(
            list(command),
            124,
            stdout or "",
            f"{stderr or ''}\n{message}".strip(),
        )
    except BaseException:
        _terminate_process_tree(process)
        communication.wait(1)
        raise


class _Communication:
    """Bound communicate() even when detached descendants retain pipe handles."""

    def __init__(self, process: subprocess.Popen[str]) -> None:
        self.process = process
        self.stdout = ""
        self.stderr = ""
        self.done = threading.Event()
        self.thread = threading.Thread(target=self._run, daemon=True)

    def start(self) -> None:
        self.thread.start()

    def wait(self, timeout_seconds: float) -> bool:
        return self.done.wait(timeout_seconds)

    def result(self) -> tuple[str, str]:
        return self.stdout, self.stderr

    def _run(self) -> None:
        try:
            self.stdout, self.stderr = self.process.communicate()
        except (OSError, ValueError):
            # Streams may be closed by the timeout cleanup path.
            pass
        finally:
            self.done.set()


def _terminate_process_tree(process: subprocess.Popen[str]) -> None:
    if process.poll() is not None:
        return
    if os.name == "nt":
        try:
            subprocess.run(
                ["taskkill.exe", "/PID", str(process.pid), "/T", "/F"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=3,
                check=False,
            )
        except (subprocess.TimeoutExpired, OSError):
            pass
    else:
        try:
            os.killpg(process.pid, signal.SIGTERM)
            process.wait(timeout=5)
        except (ProcessLookupError, subprocess.TimeoutExpired):
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
    if process.poll() is None:
        process.kill()
