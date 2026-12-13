#!/usr/bin/env python3
"""Write the one-line entry for the 400-line config excuse bounty."""

import os

ENTRY = (
    "Hello world is shy, so its config file runs 400 lines: "
    "399 of throat-clearing, then one brave little print."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise RuntimeError("entry.txt does not match the intended line")
    if os.stat(OUTPUT_PATH).st_mode & 0o777 != 0o644:
        raise RuntimeError("entry.txt must have mode 0644")


if __name__ == "__main__":
    main()
