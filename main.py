#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart popup line to /output/entry.txt.
"""

LINE = (
    "Restart required in 9 minutes: 40 tabs, 0 saved, 2:47 a.m. proposal open \u2014 "
    "we waited for this moment; the update only moves an icon, and half your "
    "tabs won't return. [Now] [Lie to me later]"
)


def validate(line: str) -> None:
    """Enforce the gate before writing: one line, 1-199 chars, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry is {len(line)} chars, must be 1-199")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    import os

    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
