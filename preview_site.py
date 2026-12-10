#!/usr/bin/env python3
"""Serve a local static site from an E2B sandbox and print a public preview URL.

    pip install e2b-code-interpreter
    export E2B_API_KEY=...
    python preview_site.py ./site --minutes 15

Uploads every file under the folder into the sandbox, starts a static server on
port 3000, and prints the https URL. The sandbox shuts itself down after
--minutes (or immediately with Ctrl+C), so nothing is left running or billing.
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

from e2b import CommandExitException
from e2b_code_interpreter import Sandbox

PORT = 3000
REMOTE_ROOT = "/home/user/site"


def upload_folder(sbx: Sandbox, local_root: Path) -> int:
    count = 0
    for path in sorted(local_root.rglob("*")):
        if path.is_file():
            remote = f"{REMOTE_ROOT}/{path.relative_to(local_root).as_posix()}"
            sbx.files.write(remote, path.read_bytes())
            count += 1
    return count


def wait_until_serving(sbx: Sandbox, tries: int = 20) -> bool:
    for _ in range(tries):
        try:
            result = sbx.commands.run(
                f"curl -s -o /dev/null -w '%{{http_code}}' http://localhost:{PORT}/",
                timeout=10,
            )
            if result.stdout.strip() == "200":
                return True
        except CommandExitException:
            pass  # curl exits non-zero until the server is listening
        time.sleep(0.5)
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", type=Path, help="folder containing index.html")
    parser.add_argument("--minutes", type=int, default=15, help="how long to keep the preview up")
    args = parser.parse_args()

    if not os.environ.get("E2B_API_KEY"):
        sys.exit("Set E2B_API_KEY first (https://e2b.dev/dashboard).")
    if not (args.folder / "index.html").is_file():
        sys.exit(f"{args.folder}/index.html not found.")

    lifetime = args.minutes * 60
    sbx = Sandbox.create(timeout=lifetime + 60)
    try:
        n = upload_folder(sbx, args.folder)
        sbx.commands.run(
            f"python3 -m http.server {PORT} --directory {REMOTE_ROOT}",
            background=True,
        )
        if not wait_until_serving(sbx):
            sys.exit("Server did not come up; check the sandbox logs.")

        url = f"https://{sbx.get_host(PORT)}"
        print(f"Uploaded {n} files to sandbox {sbx.sandbox_id}")
        print(f"Preview: {url}")
        print(f"Live for {args.minutes} min. Ctrl+C to stop early.")
        time.sleep(lifetime)
    except KeyboardInterrupt:
        print("\nStopping early.")
    finally:
        sbx.kill()
        print("Sandbox killed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
