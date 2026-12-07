"""Write the entry line to /output/entry.txt."""

import os

ENTRY = "You resolved all 23 of my review comments as 'done', pushed zero new commits, and re-requested my review at 5:59 p.m. on Friday."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
