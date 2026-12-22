#!/usr/bin/env python3
"""Write the Christmas tree's one-line complaint to /output/entry.txt.

The bounty wants a single line, at most 200 characters, spoken by the
tree itself on Christmas morning. Generic crooked-star and dry-bowl
complaints are what the whole field will enter, so this line stacks
three concrete grievances in the tree's own tired voice -- weeks spent
upright, the cat using it as a fire escape at 3 a.m., children
shredding wrapping paper at dawn -- then lands its twist in the final
words: a plea for water before Grandpa hangs his dentures on it again.
No network, no dependencies.
"""

import os

GRIEVANCES = "Three weeks upright, glass balls in my hair"
NIGHT_SHIFT = "the cat up me at 3 a.m."
DAWN = "kids shredding paper at six"
TWIST = "water me before Grandpa hangs his dentures on me again"


def build_line() -> str:
    """Assemble the single entry line and enforce the contest gate.

    Gate: /output/entry.txt is UTF-8 text, 1-200 characters, one line.
    """
    line = f"{GRIEVANCES}, {NIGHT_SHIFT}, {DAWN} — {TWIST}."
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 200, len(line)
    assert "dentures" in line and "cat" in line
    assert "star" not in line and "tinsel" not in line
    assert "http" not in line and "www." not in line
    # One sentence only: the sole full stop is the final character,
    # so the tree spends its whole complaint in a single breath.
    assert line.endswith(".") and line.count(".") == 3  # 3 a.m. dots + final
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
