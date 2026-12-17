"""Entry for the make.fun self-incriminating bug lines jam.

The joke is a punctuality complaint that convicts its own reporter:
the mail app did nothing but obey, sending a resignation at exactly
9 a.m. sharp -- and the final word reveals who set that schedule, and
in what state. One concrete scene, no technical vocabulary, and the
blunder only lands on the last word.
"""

import os

# Intent: keep the complaint deadpan and let "drunk" be the whole confession.
LINE = (
    "Email app sent my resignation at 9 a.m. sharp, "
    "exactly as I scheduled it drunk"
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
