"""Emit the bundled one-liner for the Life With AI Assistants bounty.

The joke lives in entry.txt beside this file. This program validates it
against the gate (UTF-8, a single line, 1 to 140 characters) and copies
it byte-for-byte to the output directory the grader provides.
"""

import os
import sys

MAX_CHARS = 140


def bundled_entry_path():
    """Return the path of entry.txt shipped next to this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def output_entry_path():
    """Return where the grader expects the entry to be written."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def read_and_validate(path):
    """Read the bundled entry and check it against the gate rules."""
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")  # raises if the file is not UTF-8
    line = text.strip()
    if not line:
        raise ValueError("entry.txt is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; the cap is %d" % (len(line), MAX_CHARS)
        )
    # Normalise to the line plus exactly one trailing newline, so stray
    # blank lines in the bundled file can never reach the gate.
    payload = (line + "\n").encode("utf-8")
    return payload, line


def main():
    source = bundled_entry_path()
    payload, line = read_and_validate(source)

    destination = output_entry_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(payload)

    # Verify the output landed intact before declaring success.
    with open(destination, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise IOError("output entry.txt does not match the bundled entry")

    print("Wrote %d-character entry to %s" % (len(line), destination))
    return 0


if __name__ == "__main__":
    sys.exit(main())
