"""Entry for make.fun's "The Funniest Excuse You Overslept With" bounty.

The whole entry is one line: the excuse below. Running this module writes
that line, UTF-8 encoded with a single trailing newline, to ``output.txt``
inside ``$MAKEFUN_OUTPUT_DIR`` (falling back to ``./out`` when the variable
is unset or empty). The output is a fixed constant, so every run produces
byte-identical bytes: no clock, no randomness, no network, no arguments.
"""

import os
from pathlib import Path

# The excuse itself. The joke: the morning routine happened, just not
# while awake -- so as far as the brain's attendance sheet is concerned,
# the day had already started and sleep was merely a well-earned break.
EXCUSE = (
    "I dreamed I got up, showered, dressed, and commuted to work, "
    "so my brain clocked me in, marked me present, and sent me back to sleep."
)

OUTPUT_NAME = "output.txt"


def output_dir() -> Path:
    """Return the directory the grader expects the entry to write into."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path.cwd() / "out"


def main() -> int:
    """Write the excuse to ``output.txt`` and report success."""
    destination_dir = output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    payload = (EXCUSE + "\n").encode("utf-8")
    destination = destination_dir / OUTPUT_NAME
    destination.write_bytes(payload)
    # The grader reads the output as a different user, so keep the file
    # world-readable regardless of the process umask.
    destination.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
