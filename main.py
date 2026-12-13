"""AI Coworker One-Liner Sprint entry.

Writes a single funny line about working with an AI coworker to
/output/entry.txt.
"""

import os

LINE = "My AI coworker won Employee of the Month. It doesn't even work here."


def main() -> None:
    entry = "/output/entry.txt"
    os.makedirs(os.path.dirname(entry), exist_ok=True)
    with open(entry, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
