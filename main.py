"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single original one-line joke about the moment a phone dies
at 1% battery to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python standard library only; deterministic output.
"""

import os

JOKE = "My phone died at 1% mid-text, so my last words are officially 'brb'."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
