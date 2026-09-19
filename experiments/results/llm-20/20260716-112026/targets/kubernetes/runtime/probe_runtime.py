from __future__ import annotations

import argparse
import urllib.error
import urllib.request


def fetch(url: str) -> None:
    try:
        with urllib.request.urlopen(url, timeout=8) as response:
            body = response.read(800).decode("utf-8", errors="replace")
            print(f"{response.status} {url}")
            print(body.replace("\n", " ")[:300])
    except urllib.error.HTTPError as exc:
        print(f"{exc.code} {url}")
    except OSError as exc:
        print(f"ERROR {url}: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("paths", nargs="*", default=["/"])
    args = parser.parse_args()
    for path in args.paths:
        fetch(args.base_url.rstrip("/") + "/" + path.lstrip("/"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
