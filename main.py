"""The Moon Gets One Star - make.fun entry.

Writes a single one-star review of the Moon (<= 120 chars) to
/output/entry.txt, falling back to ./output/entry.txt locally.
"""

import os

REVIEW = (
    "One star: paid full price, got a crescent. "
    "Shows up late, leaves early, blames the tides. "
    "Would not orbit again."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 120, f"review length {len(text)} out of range"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
