"""One Line, Real Pain: Deploying on a Friday entry.

Writes one original line about deploying code on a Friday to
/output/entry.txt. The competition gate allows 1 to 140 characters.
"""

import os

# Named beats: the Friday deploy, the bugs settling in over the weekend,
# and their Monday-morning introduction.
DEPLOY = "I deployed on Friday so the bugs could have the whole weekend"
SETTLE = "to settle in"
REVEAL = "before introducing themselves on Monday."

LINE = f"{DEPLOY} {SETTLE} {REVEAL}"

MAX_CHARS = 140


def build_line() -> str:
    """Return the line, checked against the gate."""
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
