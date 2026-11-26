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


def word_count(line: str) -> int:
    """Count the words in one topping pitch."""
    return len(line.split())


def entry_summary(line: str) -> dict:
    """Summarise one pitch: characters, words, and the 1-200 char budget."""
    return {
        "chars": len(line),
        "words": word_count(line),
        "budget": 200 - len(line),
    }


def write_entry(line: str, path: str = "/output/entry.txt") -> None:
    """Write the pitch to disk and verify it by reading it back."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "read-back mismatch"


def log_stats(line: str) -> None:
    """Log pitch stats to stderr so stdout and the entry stay untouched."""
    summary = entry_summary(line)
    message = (
        "entry stats: {chars} chars, {words} words, "
        "{budget} chars of budget left\n".format(**summary)
    )
    os.write(2, message.encode("utf-8"))


def main() -> None:
    line = validate_line(LINE)
    log_stats(line)
    write_entry(line)


if __name__ == "__main__":
    main()
