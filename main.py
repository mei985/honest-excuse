#!/usr/bin/env python3
"""The Honest Excuse entry for make.fun.

One line: the excuse you give your boss for missing a deadline,
honest enough that it might actually work.
Running this file writes that line to entry.txt.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry it's late: I spent two days 'thinking about the approach,' "
    "one day panicking quietly, and only started when the panic got "
    "louder than the procrastination. It's nearly done, it's better "
    "for the delay, and I'd rather tell you that than invent a server."
)
MAX_CHARS = 280


def validate(text):
    """Check the one-line gate before anything is written."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is too long: %d chars" % len(text))
    return text


def output_path(argv):
    """Pick the output file from argv, OUTPUT_DIR, or /output."""
    if len(argv) > 1:
        folder = Path(argv[1])
    else:
        folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main(argv=None):
    text = validate(ENTRY)
    target = output_path(sys.argv if argv is None else argv)
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)  # graders read the output as another user
    print(text)
    print("(%d chars, limit %d)" % (len(text), MAX_CHARS))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
