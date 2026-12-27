"""Forgot-password excuse: a season, 2026 and a shout.

Prints the entry and writes it to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY = (
    "Sorry, it's a season, 2026 and a shout. IT rotates it every "
    "90 days, and I no longer know which season of my life this is."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    path = write_entry(output_dir())
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))
    assert 1 <= len(ENTRY) <= 140
    print(ENTRY)


if __name__ == "__main__":
    main()
