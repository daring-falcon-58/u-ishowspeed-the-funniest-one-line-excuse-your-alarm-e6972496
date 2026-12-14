"""Print the alarm clock's excuse: one line, in the clock's own voice.

The line lives in entry.txt next to this file so the exact text the judge
reads is the exact text in the repository. Standard library only.
"""

from pathlib import Path


def load_line() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    return path.read_text(encoding="utf-8").strip()


def main() -> None:
    print(load_line())


if __name__ == "__main__":
    main()
