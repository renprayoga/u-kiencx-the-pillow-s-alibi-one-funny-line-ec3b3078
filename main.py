"""The Cold Side Restart — one funny line, spoken by the pillow.

The pillow defends itself in court: its owner flipped it to the cold
side one minute before the alarm, which any pillow will tell you is a
brand-new pillow — and a brand-new pillow restarts the eight hours.
"""

import os

LINE = (
    "Your Honor, he flipped me to the cold side at 6:59 — that's a "
    "brand-new pillow, so the eight hours restarted. Blame the "
    "warranty, not me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
