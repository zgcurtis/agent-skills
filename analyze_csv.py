#!/usr/bin/env python3
"""Run a pandas analysis of a CSV inside an E2B sandbox and save any charts locally.

    pip install e2b-code-interpreter
    export E2B_API_KEY=...
    python analyze_csv.py data.csv analysis.py --out ./out

`analysis.py` is ordinary Python (pandas, matplotlib) that reads /home/user/data.csv.
It is executed in the sandbox's Jupyter kernel, never on this machine. Printed output
is echoed here; every chart the code displays is saved to --out as a PNG.
"""
from __future__ import annotations

import argparse
import base64
import os
import sys
from pathlib import Path

from e2b_code_interpreter import Sandbox

REMOTE_CSV = "/home/user/data.csv"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("csv", type=Path)
    parser.add_argument("code", type=Path, help="Python file to run against the CSV")
    parser.add_argument("--out", type=Path, default=Path("out"))
    args = parser.parse_args()

    if not os.environ.get("E2B_API_KEY"):
        sys.exit("Set E2B_API_KEY first (https://e2b.dev/dashboard).")

    args.out.mkdir(parents=True, exist_ok=True)
    sbx = Sandbox.create(timeout=600)
    try:
        sbx.files.write(REMOTE_CSV, args.csv.read_bytes())
        execution = sbx.run_code(args.code.read_text(encoding="utf-8"))

        for line in execution.logs.stdout:
            print(line, end="")
        for line in execution.logs.stderr:
            print(line, end="", file=sys.stderr)

        if execution.error:
            print(f"\n{execution.error.name}: {execution.error.value}", file=sys.stderr)
            return 1

        saved = 0
        for i, result in enumerate(execution.results):
            if result.png:
                path = args.out / f"chart_{i + 1}.png"
                path.write_bytes(base64.b64decode(result.png))
                saved += 1
                print(f"saved {path}")
        print(f"\n{saved} chart(s) saved to {args.out}/")
    finally:
        sbx.kill()
    return 0


if __name__ == "__main__":
    sys.exit(main())
