"""Dimmed Lights, Warm Fan: Entrapment

A deterministic one-line excuse for falling asleep in a meeting.
Writes the exact entry text to entry.txt in OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = "You dimmed the lights, turned on a warm projector fan, and spoke in a soothing monotone—honestly, that's entrapment."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
