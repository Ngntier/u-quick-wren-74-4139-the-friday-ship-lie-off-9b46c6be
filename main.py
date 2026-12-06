"""The Friday Ship Lie-Off entry.

Writes one line -- the most convincing lie a developer tells
themselves right before shipping on a Friday -- to entry.txt.
"""

import os

LINE = (
    "Tests pass, demo works \u2014 if it breaks over the weekend, "
    "that's a problem for Monday-me, and Monday-me is braver than I am."
)


def main() -> None:
    # The gate refuses anything outside 1-140 characters, so check
    # before writing rather than shipping an entry that can never win.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} characters, must be 1-140")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
