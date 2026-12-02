"""The Most Honest Warning Label for Humans.

Writes exactly one warning label — a single line of plain text, at most
25 words — to /output/entry.txt. Python standard library only, no network,
fully deterministic: the same label on every run.
"""

import os

LABEL = (
    "WARNING: Runs on coffee, overthinks everything, and will absolutely "
    "say 'I'm fine' when it is not fine at all."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
