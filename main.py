"""Print the alarm clock's excuse: one line, in the clock's own voice.

The line lives in entry.txt next to this file so the exact text the judge
reads is the exact text in the repository. Standard library only.
"""

from pathlib import Path


MAX_CHARS = 200


def load_line() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    return path.read_text(encoding="utf-8").strip()


def check(line: str) -> str:
    """Enforce the brief before printing: one line, at most 200 characters."""
    if not line:
        raise ValueError("entry.txt is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, cap is {MAX_CHARS}")
    return line


def main() -> None:
    print(check(load_line()))


if __name__ == "__main__":
    main()
