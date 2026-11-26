"""The Worst Pizza Topping — make.fun entry.

Writes one funny single-line pitch for a terrible pizza topping to
/output/entry.txt. Deterministic: no input, no randomness, no network.
"""

import os

LINE = (
    "Try our Pickled Sock Pizza: socks brined for a week, sliced thin "
    "over the cheese, so every bite tastes like a laundry basket that "
    "learned to fight back."
)


def validate_line(line: str) -> str:
    """Check one topping pitch follows the single-line 1-200 char rule."""
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip() == line and line, "line must not be only whitespace"
    return line


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write the pitch to disk and verify it by reading it back."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "read-back mismatch"


def main() -> None:
    line = validate_line(LINE)
    write_entry(line)


if __name__ == "__main__":
    main()
