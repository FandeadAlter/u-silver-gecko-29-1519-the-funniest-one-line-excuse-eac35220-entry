"""Write the one-line excuse entry to ``entry.txt``.

The entry is a single line of at most 160 characters. It is written
without a trailing newline to ``OUTPUT_DIR`` (default ``/output``),
and the resulting file is explicitly given mode ``0o644``.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I dreamed we'd finished 40 minutes early, "
    "and waking up felt like volunteering for overtime."
)


def validate(entry: str) -> str:
    """Return ``entry`` after checking it is one line of <=160 chars."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 160:
        raise ValueError(f"entry is {len(entry)} characters; limit is 160")
    if entry[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation (. ! ?)")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def main() -> None:
    """Validate the entry and write it byte-exactly to entry.txt."""
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(
            f"OUTPUT_DIR={output_dir} exists but is not a directory"
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry.encode("utf-8"))
    os.chmod(output_path, 0o644)
    print(entry)


if __name__ == "__main__":
    main()
