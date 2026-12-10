#!/usr/bin/env python3
"""Write the competition entry to ``entry.txt``.

Contract:
    * The file content is exactly ``ENTRY`` — no trailing newline, UTF-8 encoding.
    * Destination directory: ``$MAKEFUN_OUTPUT_DIR`` when set, else ``/output``.
    * The destination directory is created (including parents) if missing.
    * Standard library only; no output is printed on success.
"""

from __future__ import annotations

import os
import pathlib

ENTRY = "I ran them in simulation — my simulation of a codebase where they pass."

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> pathlib.Path:
    """Return the directory the entry should be written to."""
    return pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def write_entry(destination: pathlib.Path) -> pathlib.Path:
    """Create ``destination`` if needed and write ``ENTRY`` into it."""
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / OUTPUT_FILENAME
    path.write_text(ENTRY, encoding="utf-8")
    return path


def main() -> None:
    write_entry(output_dir())


if __name__ == "__main__":
    main()
