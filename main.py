#!/usr/bin/env python3
"""The Product Photo Prompt Formula — make.fun entry.

Writes the two-line entry text to entry.txt in the directory named by
the OUTPUT_DIR environment variable if set, else /output, falling back
to entry.txt beside this file if that directory is not writable.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "FORMULA: Studio photo of [PRODUCT: material+colour+detail], centred, "
    "fills 75% frame, [ANGLE: 45°/flat-lay/eye-level], [LENS: 85mm f/8], "
    "[LIGHT: softbox upper-left, bounce right, rim light], on "
    "[BACKGROUND: seamless pastel/stone/linen], [ONE PROP proving use], "
    "true colour, crisp reflections, soft shadow, negative space, "
    "square crop, [STYLE: premium hero/minimal editorial]. "
    "Negative: no hands, text, logos, clutter, warped labels.\n"
    "EXAMPLE: Studio photo of amber glass soy candle, tin lid beside it, "
    "centred, fills 75% frame, 45° angle, 85mm f/8, softbox upper-left, "
    "bounce right, rim light, seamless warm-white background, wooden "
    "matches lower-right, true colour, crisp reflections, soft shadow, "
    "square crop, premium hero. "
    "Negative: no hands, text, logos, clutter."
)


def write_entry():
    """Write ENTRY_TEXT to entry.txt and return the path written."""
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    target = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "entry.txt"
        target.write_text(ENTRY_TEXT, encoding="utf-8")
    return target


REQUIRED_SLOTS = (
    "[PRODUCT:",
    "[ANGLE:",
    "[LENS:",
    "[LIGHT:",
    "[BACKGROUND:",
    "[ONE PROP",
    "[STYLE:",
    "EXAMPLE:",
)


def self_check(path):
    """Re-read entry.txt and assert it meets every entry requirement."""
    text = path.read_text(encoding="utf-8")
    assert text == ENTRY_TEXT, "entry.txt does not equal the intended text"
    assert len(text.split()) < 120, "word count must be under 120"
    assert len(text) <= 780, "character count must be at most 780"
    for slot in REQUIRED_SLOTS:
        assert slot in text, f"missing required slot: {slot}"


def main():
    self_check(write_entry())


if __name__ == "__main__":
    main()
