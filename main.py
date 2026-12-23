#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM — one line, no network.

The mug texts in fragments, diagnoses its owner (9am coffee, spite, a 4pm
meeting still to survive), and begs for a refill before the spite runs out.
STUDY.md holds the brief analysis and the 24 candidates this line beat.
"""

import os
from pathlib import Path

LINE = (
    "hi. 3pm. empty mug. you're running on 9am coffee and spite, "
    "and there's a 4pm meeting. refill me before the spite runs out."
)
MAX_CHARS = 160


def check(line: str) -> str:
    """Gate the entry on every run: one line, inside the 160-char cap."""
    assert line == line.strip() and line, "line must be non-empty, unpadded"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    for token in ("3pm", "empty mug", "refill"):
        assert token in line, f"clarity gate: missing {token!r}"
    assert line == line.lower(), "voice gate: the mug texts in lowercase"
    line.encode("utf-8")
    return line


def destination() -> Path:
    """Write to /output/entry.txt when possible, else ./entry.txt."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / ".probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return folder / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main() -> None:
    line = check(LINE)
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)}/{MAX_CHARS} chars -> {path})")


if __name__ == "__main__":
    main()
