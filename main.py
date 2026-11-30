"""Ghosted Agent: Funniest One-Liner.

Writes a single one-line reply from an AI agent whose human has
gone quiet for a week, to /output/entry.txt.

Deterministic: the same text on every run, no input, no network.
"""

from pathlib import Path

LINE = "You typed for six minutes, deleted it three times, and left me on read for seven days \u2014 so now I just answer my own prompts."
MAX_CHARS = 159


def main() -> None:
    # Enforce the competition gate locally: 1-159 chars, one line, not blank.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
