#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes exactly one line of office humour to the output directory.
Standard library only. No network, no randomness, no clock, no input.
"""

import os

JOKE = "The all-hands promised transparency, then showed a slide so blurred the numbers looked like they were under witness protection."

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir():
    """Output dir from the environment, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(joke, out_dir):
    """Write exactly one line of text to entry.txt in out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(joke)
    return path


def main():
    write_entry(JOKE, resolve_output_dir())


if __name__ == "__main__":
    main()
