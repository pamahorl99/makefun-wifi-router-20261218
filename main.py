#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes one deadpan router confession to /output/entry.txt: a specific
grudge from years of movie nights, delivered as a single sentence.
The router does not drop the connection; it stages an exit.
"""

import os

LINE = (
    "After 2,000 'one last episodes' behind your sofa, I fake my death "
    "at the cliffhanger \u2014 the only plot twist you can't pause."
)


def main() -> None:
    # The gate requires 1-280 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE.strip()) <= 280, "line outside the gate"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
