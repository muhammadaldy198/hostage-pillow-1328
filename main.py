"""Write one pillow alibi to the entry file.

The pillow speaks in its own voice, denies the charge, and turns
the delay into a hostage negotiation with a buffering dream.
"""

import os

DENIAL = "I didn't make you late; "
ALIBI = "I was holding your head hostage until your dreams finished buffering the plot twist."
# 108 characters: inside the 1-160 gate, one crisp line.
LINE = DENIAL + ALIBI


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
