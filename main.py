"""make.fun bounty entry: Why Every Variable Is Now data2.

Writes the one-line entry to /output/entry.txt.
"""

import os

REASON = "I renamed every variable to data2 because descriptive names were a single point of failure"
RESULT = "now every value answers to one name, and the codebase is finally consistent."

LINE = REASON + " — " + RESULT

assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
assert "\n" not in LINE, "entry must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
