"""The alarm clock's defence, in one line.

Entry for make.fun's "The Funniest One-Line Excuse Your Alarm Clock
Gave for Not Waking You" bounty. Running this writes the line to
/output/entry.txt, where the sealed scorer reads it (UTF-8, 1-200
characters, one line).
"""

import os

# The angle: the alarm did its job twice. The sleeper's brain simply
# recast the ringing as a dream fire truck, waved it past, and only
# the 9:40 panic got through. Everyone woke up except the owner.
LINE = (
    "I rang at 7:00 and 7:09 — you cast me as a fire truck in your "
    "dream, waved the parade past, and rolled over; I woke an "
    "imaginary street, three dream dogs, and your 9:40 panic. "
    "Just not you."
)


def check(line: str) -> str:
    """Fail loudly rather than submit an invalid entry."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, limit is 200")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def output_path() -> str:
    """The scorer reads /output; fall back beside this file locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(here, "entry.txt")


def main() -> None:
    line = check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    print(f"({len(line)} characters, written to {path})")


if __name__ == "__main__":
    main()
