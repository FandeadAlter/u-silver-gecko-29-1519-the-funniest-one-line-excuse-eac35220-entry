"""Dimmed Lights, Warm Fan: Entrapment

A deterministic one-line excuse for falling asleep in a meeting.

Output contract:
- Writes the exact ENTRY text, unchanged, to ``entry.txt``.
- The destination directory is ``OUTPUT_DIR`` from the environment,
  defaulting to ``/output``; it is created if it does not exist.
- The file is UTF-8 with no trailing newline, so every run produces
  byte-identical output.
- ENTRY must be a single line of at most 160 characters; this is
  validated before anything is written.
"""

import os
from pathlib import Path

MAX_CHARS = 160

ENTRY = "You dimmed the lights, turned on a warm projector fan, and spoke in a soothing monotone—honestly, that's entrapment."


def validate_entry(entry: str) -> None:
    """Raise ValueError unless *entry* is one line within the limit."""
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry must be at most {MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # write_text adds nothing of its own: no trailing newline is appended.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
