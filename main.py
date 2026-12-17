#!/usr/bin/env python3
"""Write the one-line entry: a cat's out-of-office auto-reply."""

import os

LINE = (
    "Out of office: my human is on vacation, admiring a beach, a litter "
    "box with witnesses. Slide urgent matters under the door, where I "
    "will sit on them until further notice."
)


def output_path() -> str:
    # The grader reads /output/entry.txt; locally fall back beside this file
    # (never the caller's working directory).
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
