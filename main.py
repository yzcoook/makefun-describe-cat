"""Describe Your Cat in One Line — make.fun entry.

Writes one original line describing a fictional cat to /output/entry.txt.
"""

import os

LINE = (
    "Miso, my one-eyed ginger tabby, steals one sock every night at 4 a.m., "
    "drags it to the bathtub, and sits guarding it until breakfast, as if rent were due."
)

# The gate requires one line of 1-199 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 199, "entry line must be a single line of 1-199 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
