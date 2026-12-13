"""AI Coworker One-Liner Sprint entry.

Writes a single funny line about working with an AI coworker to
/output/entry.txt.
"""

import os

LINE = "My AI coworker won Employee of the Month. It doesn't even work here."


def main() -> None:
    # Gate (RULES.txt): the entry must be exactly one line of 1-120 chars.
    line = LINE.strip()
    if not line or "\n" in line or len(line) > 120:
        raise ValueError("entry violates the one-liner gate")
    entry = "/output/entry.txt"
    os.makedirs(os.path.dirname(entry), exist_ok=True)
    with open(entry, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
