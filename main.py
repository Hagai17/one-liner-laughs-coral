"""One-Liner Laughs — entry program (program/v1).

Writes the entry line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "My cat brought me a dead mouse, watched me cook dinner, then brought "
    "me a slower one — so I could learn."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
