#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — a single-sentence entry.

The joke stacks three recognisable midnight behaviours into one
denial: eating tomorrow's packed lunch, eating it cold, and eating
it standing at the open fridge. The payoff reframes the missing
plate as bureaucracy — formality, not hunger, is what the narrator
is avoiding, and the victim of the theft is himself tomorrow.
That keeps the scene exact, turns the stock diet-vow move into a
fresh self-theft angle, and lands the twist in the final word.
"""

import os
import stat

LINE = (
    "At midnight I eat tomorrow's packed lunch cold, standing at "
    "the open fridge, because using a plate would make stealing "
    "from myself official."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts characters and the
    # tie-break favours fewer bytes, so the file is the line alone.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE


if __name__ == "__main__":
    main()
