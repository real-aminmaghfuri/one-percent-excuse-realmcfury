"""The One Percent Excuse — entry program.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. The line is a fixed string, so the
program is fully deterministic: no clock, no randomness, no network,
no environment reads, no input files.

The line is 75 characters, inside the competition gate of 1–200 characters.
"""

import os

ENTRY = "I could have warned you, but your face right now was worth my last percent."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
