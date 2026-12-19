#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight: one line, at most 140 characters.

Candidate selection: ten lines were drafted and the first, most obvious
idea (drool / blaming the mattress) was discarded as the line thousands
of other pillows would send. Cold-side and phone-under-the-pillow lines
were also dropped as well-worn sleep jokes. The winner accuses and
protects the sleeper directly ("you rehearsed ... into my seam"),
carries one mundane, exact detail (six rehearsals, 1:07 a.m.), and closes
on a refusal instead of a complaint: the pillow will hold the secret
overnight but will not deliver the talk for you. Only a pillow could
send it, and the last beat lands on the closing period.
"""
import os
import sys

LINE = (
    "You rehearsed 'we need to talk' into my seam six times at 1:07 a.m. "
    "Sleep first; I'm not delivering it for you."
)


def validate(line: str) -> None:
    """Gate guard: 1-140 chars, single line, non-blank, ends with a period."""
    if not line or not line.strip():
        sys.exit(1)
    if "\n" in line or "\r" in line:
        sys.exit(1)
    if not 1 <= len(line) <= 140:
        sys.exit(1)
    if not line.endswith("."):
        sys.exit(1)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline


if __name__ == "__main__":
    main()
