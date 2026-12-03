"""Entry for make.fun's "The Easiest Bounty in the World" bounty.

Writes exactly one word to /output/entry.txt and nothing else.
Python 3.13 standard library only; deterministic, no network,
no reading of any other file.
"""

import os

WORD = "defenestration"
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main():
    was_missing = not os.path.isdir(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    if was_missing:
        # Only chmod a directory this run created itself; never
        # chmod a pre-existing directory (e.g. one the grader made).
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
