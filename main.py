#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — one-line entry."""

import os
from pathlib import Path

ENTRY = "Sorry — I dreamed I got ready and left, so I stayed in bed rather than do it twice."
# Pre-encode once so every run emits exactly the same UTF-8 bytes,
# with a single trailing newline and nothing else.
ENTRY_BYTES = (ENTRY + "\n").encode("utf-8")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(configured) if configured else Path("./out")) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(ENTRY_BYTES)
    os.chmod(target, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
