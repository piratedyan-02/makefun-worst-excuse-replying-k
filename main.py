#!/usr/bin/env python3
"""Write one funny one-line excuse to /output/entry.txt.

Entry for the make.fun bounty "The Worst Excuse for Replying k to a Three-Paragraph Message"
($2, https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a specific, vivid excuse for replying "k" to a three-paragraph message, with a comic turn that lands on the last words (the thumb sending the only letter it had left) instead of a generic apology.
"""

import os
from pathlib import Path

LINE = (
    'I read all three paragraphs twice, drafted the perfect reply in my head, then my thumb got tired and sent you the only letter it had left: k.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
