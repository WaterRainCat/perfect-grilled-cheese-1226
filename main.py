#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to the output directory.

The line is fixed so two grading runs produce byte-identical output.
It is inside the 200-character gate.
"""
import os

LINE = (
    "Mayo outsides of two ½-inch sourdough slices, fill edge-to-edge with "
    "60g grated sharp cheddar, 30g Gruyère, 1 tsp Dijon, fry medium-low "
    "4 min a side till deep gold, lid last min, rest 60 sec, pull."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
