"""Solana One-Liner Open entry.

Writes a single line of copy pitching the Solana network to someone
who has never used it. Pure standard library, no network, no clock,
no randomness; the output is byte-identical on every run.
"""

import os
import stat

LINE = "Solana confirms your payment before you finish lifting your finger off the button."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    # Self-check the competition gate: 1-200 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line outside the 1-200 character gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
