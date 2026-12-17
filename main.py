"""Writes a three-word production outage alert with a parenthetical reason."""

import os

LINE = "Friday Deploy Curse (the database has filed a restraining order)"


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 140, "the entry must fit the 140-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
