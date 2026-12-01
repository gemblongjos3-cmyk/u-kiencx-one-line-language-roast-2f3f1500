"""Entry for make.fun's "One-Line Language Roast" bounty.

The program writes a one-line roast of a programming language to
/output/entry.txt.
"""

import os

ENTRY = "JavaScript: where == is a suggestion and [] + [] is an empty string with confidence."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning roast, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
