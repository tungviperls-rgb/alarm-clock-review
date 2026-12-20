"""Emit a one-line alarm-clock review for the make.fun contest.

The review is kept as a single literal below. Before anything is
written, the blurb is checked against the contest shape: exactly one
line, no tabs, no doubled spaces, and at most 140 characters when
counted both as characters and as UTF-8 bytes.
"""

import os
import stat
from pathlib import Path

REVIEW_BLURB = "Five stars: it woke my neighbor through the wall at 6:15; now he bangs back at 6:14 like a second alarm."
MAX_LENGTH = 140


def check_blurb(text):
    """Raise ValueError unless *text* fits the one-line review rules."""
    if not text or text.strip() != text:
        raise ValueError("review must be non-empty with no edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if "\t" in text:
        raise ValueError("review must not contain tab characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("review must not contain control characters")
    if "  " in text:
        raise ValueError("review must not contain double spaces")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"review is {len(text)} characters, over {MAX_LENGTH}")
    byte_count = len(text.encode("utf-8"))
    if byte_count > MAX_LENGTH:
        raise ValueError(f"review is {byte_count} UTF-8 bytes, over {MAX_LENGTH}")


def output_directory():
    """Return MAKEFUN_OUTPUT_DIR when set, otherwise the /output mount."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main():
    check_blurb(REVIEW_BLURB)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    entry_path.write_text(REVIEW_BLURB + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(REVIEW_BLURB)


if __name__ == "__main__":
    main()
