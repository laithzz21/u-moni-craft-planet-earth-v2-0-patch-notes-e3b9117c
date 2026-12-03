#!/usr/bin/env python3
"""Write the Planet Earth v2.0 patch-note entry for this make.fun bounty.

The brief asks for one dry, witty line in software-changelog voice: a fix
shipped, a regression, or a known issue, in at most 160 characters. This
entry frames the end of the ice age as a fix whose summer build shipped
with unwanted extras.
"""

import os
from pathlib import Path

ENTRY = (
    "Known issue: v2.0 fixed the ice age, but summer now ships with "
    "wildfires, floods, and a heatwave subscription nobody remembers signing up for."
)


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) > 160:
        raise ValueError("entry exceeds the 160-character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if "  " in entry:
        raise ValueError("entry must not contain repeated spaces")
    if not entry.startswith("Known issue:"):
        raise ValueError("entry must open in changelog voice as a known issue")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    actual = path.read_bytes()
    assert actual == expected, "read-back verification failed: output mismatch"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
