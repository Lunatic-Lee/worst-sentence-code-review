#!/usr/bin/env python3
"""Write the contest entry sentence to /output/entry.txt.

Stdlib only. No network, no git history, no secrets, no files
outside this program and /output/entry.txt.
"""

import os

ENTRY = (
    "Your variable is named data2_final, your PR touches 47 files "
    "with zero tests, and I approved it anyway — the last "
    "reviewer who asked questions doesn't work here anymore."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert len(ENTRY) == 169, f"entry length {len(ENTRY)} != 169"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt content does not match ENTRY"
    assert len(written) == 169, f"entry.txt length {len(written)} != 169"
    assert "\n" not in written, "entry.txt must be a single line"
    assert not written.endswith("\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
