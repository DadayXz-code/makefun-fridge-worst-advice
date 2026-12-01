"""Your Fridge's Worst Advice — make.fun entry.

Writes a single line of terrible advice from a fridge to its owner
into $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Python 3.13 standard library only; fully deterministic.
"""

import os

LINE = (
    "Hide the chocolate behind the vegetables — nobody in this house "
    "has looked in that drawer since 2014, and trust me, I live in here."
)


def main() -> None:
    # The gate requires 1 to 280 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 280, "entry line out of gate bounds"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
