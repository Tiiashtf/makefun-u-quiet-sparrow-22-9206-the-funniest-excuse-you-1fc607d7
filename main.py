"""The funniest excuse for oversleeping, in one line.

Writes the excuse to /output/entry.txt for the judge.
"""

import os

EXCUSE = (
    "I woke on time in my dream, got promoted, and stayed asleep "
    "to thank the office plants in my speech."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
