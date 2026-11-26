"""The Moon Gets One Star — one-star review of the Moon (<=120 chars).

Writes the review to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt).
"""

import os

LINE = "One star. It runs the tides, floods my beach house, then acts like gravity made it do it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
