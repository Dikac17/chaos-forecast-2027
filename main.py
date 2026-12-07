#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open -- entry writer.

Writes a single-line 2027 economic-crisis forecast to /output/entry.txt.
Pure stdlib, fully deterministic: the same input always produces the same
byte-identical output, with no network, no clock, no environment input.

The forecast line is a fixed, literal string baked into this file. The
writer validates it before writing (internal gate) so a malformed line can
never reach the output: it must be non-empty, non-whitespace, contain no
embedded newline, and fit within the 140-character limit from the brief.
"""

import os
import sys

FORECAST = (
    "In 2027 the card is declined at the grocery till \u2014 "
    "minimum payment $412, balance $38,000, payday nine days away."
)

MAX_CHARS = 140
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line: str) -> None:
    """Internal gate: reject any line that would violate the brief."""
    if not line:
        raise ValueError("forecast line is empty")
    if not line.strip():
        raise ValueError("forecast line is whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("forecast line must be a single line (no newline)")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "forecast line is %d chars, over the %d-char limit"
            % (len(line), MAX_CHARS)
        )


def write_entry(line: str) -> str:
    """Write the validated line with no trailing newline, mode 0644."""
    validate(line)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = line.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    os.chmod(OUTPUT_PATH, 0o644)
    return OUTPUT_PATH


def main() -> int:
    try:
        path = write_entry(FORECAST)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(FORECAST)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
