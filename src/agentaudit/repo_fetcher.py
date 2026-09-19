from __future__ import annotations

import hashlib
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse


SUPPORTED_GIT_HOSTS = {"github.com", "gitlab.com"}


@dataclass(frozen=True)
class ResolvedTarget:
    source: str
    path: Path
    fetched: bool
    message: str


def resolve_repository_target(
    target: str,
    cache_dir: Path | None = None,
) -> ResolvedTarget:
    if is_git_url(target):
        destination = repository_cache_path(target, cache_dir or Path("datasets/repos"))
        if destination.exists():
            return ResolvedTarget(
                source=target,
                path=destination.resolve(),
                fetched=False,
                message=f"Using cached repository at {destination}.",
            )
        clone_repository(target, destination)
        return ResolvedTarget(
            source=target,
            path=destination.resolve(),
            fetched=True,
            message=f"Cloned repository to {destination}.",
        )

    path = Path(target).expanduser().resolve()
    return ResolvedTarget(
        source=target,
        path=path,
        fetched=False,
        message=f"Using local path {path}.",
    )


def is_git_url(value: str) -> bool:
    parsed = urlparse(value)
    if parsed.scheme not in {"https", "http", "ssh", "git"}:
        return False
    hostname = (parsed.hostname or "").lower()
    if hostname in SUPPORTED_GIT_HOSTS:
        return True
    return value.endswith(".git") and bool(hostname)


def repository_cache_path(url: str, cache_dir: Path) -> Path:
    parsed = urlparse(url)
    host = (parsed.hostname or "repo").lower()
    path = parsed.path.rstrip("/")
    if path.endswith(".git"):
        path = path[:-4]
    owner_repo = path.strip("/").replace("/", "-") or "repository"
    safe_name = re.sub(r"[^a-zA-Z0-9._-]+", "-", f"{host}-{owner_repo}").strip("-")
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:8]
    return (cache_dir / f"{safe_name}-{digest}").resolve()


def clone_repository(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    command = ["git", "clone", "--depth", "1", url, str(destination)]
    completed = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if completed.returncode != 0:
        message = (completed.stderr or completed.stdout or "").strip()
        raise RuntimeError(f"git clone failed for {url}: {message[:1000]}")

