"""The Product Photo Prompt Formula.

One reusable AI image prompt formula that turns any small product
into a studio-quality e-commerce photo: every photographic decision
is locked as a fill-in slot (product, angle, lens, light, background,
prop, style, negatives), followed by one filled example on a matte
sage ceramic mug. Formula plus example stays under 120 words.

Writes the entry text to /output/entry.txt, creating /output if
needed. If /output is not writable (local testing), falls back to
entry.txt beside this file. Deterministic: no network, no
randomness, no other output files.
"""

from pathlib import Path

# The entry: a slot-locked formula any seller can fill in, then the
# same formula filled for one specific small product. Kept as plain
# literals so the exact wording is easy to read and audit.
FORMULA = (
    "FORMULA: Studio photo of [PRODUCT: material+color+defining "
    "detail], centered, filling 70% of frame, [ANGLE: 45° "
    "three-quarter/flat-lay/eye-level], [LENS: 85mm f/8, sharp "
    "front-to-back], [LIGHT: softbox upper-left, white bounce right, "
    "thin rim light], on [BACKGROUND: seamless matte pastel/wet "
    "stone/natural linen], [ONE PROP proving use], true color, crisp "
    "reflections, soft shadow, negative space, square crop, [STYLE: "
    "premium e-commerce hero/minimal editorial]. Negative: no hands, "
    "text, logos, clutter, warped labels, extra products."
)

EXAMPLE = (
    "EXAMPLE: Studio photo of matte sage ceramic mug, speckled "
    "glaze, centered, filling 70% of frame, 45° three-quarter, "
    "85mm f/8, softbox upper-left, white bounce right, thin rim "
    "light, seamless warm-cream background, coffee beans lower-left, "
    "true color, crisp glaze reflections, soft shadow, square crop, "
    "premium e-commerce hero shot. Negative: no hands, text, logos, "
    "clutter."
)

ENTRY = FORMULA + "\n" + EXAMPLE


def write_entry() -> Path:
    """Write ENTRY to /output/entry.txt, or beside main.py.

    The fallback is used only when /output cannot be created or
    written, so the graded run lands in /output/entry.txt while a
    local run still succeeds.
    """
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY, encoding="utf-8")
        return fallback


def main() -> None:
    written = write_entry()
    # Read-back self-check: prove the file on disk is exactly the
    # intended entry -- valid UTF-8, under the 120-word cap, every
    # photographic slot present, and byte-for-byte the same text.
    text = written.read_bytes().decode("utf-8")
    assert text == ENTRY, "written entry does not match the intended text"
    words = len(text.split())
    assert words < 120, f"entry is {words} words, cap is under 120"
    for slot in ("[PRODUCT:", "[ANGLE:", "[LENS:", "[LIGHT:",
                 "[BACKGROUND:", "[ONE PROP", "[STYLE:", "EXAMPLE:"):
        assert slot in text, f"missing slot {slot}"


if __name__ == "__main__":
    main()
