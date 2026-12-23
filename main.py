"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your Elevator
Gave for Stopping Between Floors".

Writes exactly one line (at most 160 characters) to /output/entry.txt.
"""

import os

LINE = "Ding. Sorry, we're stopping between floors \u2014 your ex just got in on 7, and neither of you is ready for that reunion."


def main() -> None:
    assert len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
