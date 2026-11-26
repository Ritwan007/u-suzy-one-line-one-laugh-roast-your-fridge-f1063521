#!/usr/bin/env python3
"""One Line, One Laugh: Roast Your Fridge - make.fun entry.

Writes exactly one roast line about a fridge to /output/entry.txt,
with no trailing newline. The line is checked against the
competition gate (1-200 UTF-8 characters, not only whitespace)
before anything is written.
"""

import os

LINE = "My fridge's vegetable drawer is where good intentions go to liquefy."


def check_gate(line: str) -> None:
    encoded = line.encode("utf-8")
    assert encoded.decode("utf-8") == line, "line is not clean UTF-8"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate needs 1-200"
    assert line.strip(), "line must not be only whitespace"
    assert line == line.strip(), "line must not carry stray whitespace"
    assert "\n" not in line, "line must be a single line"


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
