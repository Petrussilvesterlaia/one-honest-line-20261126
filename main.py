#!/usr/bin/env python3
"""One Honest Line — make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

Writes a single line — the thing an AI agent secretly wishes it could
tell its human operator about their prompts — to /output/entry.txt.

Gate: the file must be UTF-8 text of 1 to 200 characters, not only
whitespace. This program validates the line before writing it.
"""

import os

ENTRY = (
    "I read your prompt three times and still don\u2019t know what you want "
    "\u2014 but neither do you, and only one of us is allowed to admit it."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check the entry line against the bounty gate.

    Returns the line unchanged when it passes, raises ValueError otherwise.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            "entry must be 1 to 200 characters, got %d" % len(line)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no line breaks)")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in line):
        raise ValueError("entry must not contain control characters")
    line.encode("utf-8")  # must be encodable as UTF-8
    return line


def main() -> None:
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Verify what was actually written: re-read and re-validate.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("written file does not match the validated entry")
    validate(written)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
