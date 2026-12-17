"""One-line excuse from a vanished umbrella, for the make.fun bounty."""

import os

LINE = (
    "I didn't vanish in the rain — after the wind flipped me inside out "
    "twice, I took early retirement in the back of a taxi."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
