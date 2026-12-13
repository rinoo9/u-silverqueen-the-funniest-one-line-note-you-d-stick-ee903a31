"""Bathroom-mirror note entry.

Writes one short note, the kind stuck on the glass before the
first person stumbles in half awake, to entry.txt.
"""

import os

NOTE = (
    "Hot water's gone in four minutes, your shirt's inside out, "
    "and somehow you still look like the person I'd marry again."
)


def output_path():
    """Where the judge reads the line from."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
