#!/usr/bin/env python3
"""Write a beginner Santal 33-inspired perfume recipe to /output/entry.txt.

Standard library only. The formula is a 100 gram batch: every ingredient
carries a gram amount and the amounts sum to exactly 100.0 g, and the
recipe text is checked against the 1000-character cap before writing.
"""

# (ingredient, grams) -- aroma materials first, then the carrier.
FORMULA = [
    ("sandalwood oil", 6.0),
    ("cedarwood oil", 3.0),
    ("ambrox", 2.0),
    ("papyrus accord (cypriol)", 1.5),
    ("cardamom oil", 1.2),
    ("leather accord", 1.0),
    ("iris butter", 0.8),
    ("violet leaf absolute", 0.5),
    ("perfumer's alcohol (190-proof)", 82.0),
    ("distilled water", 2.0),
]

TITLE = "Santal 33 at the Kitchen Table — 100 g beginner batch"

INTRO = (
    "Beginner take on Santal 33 — sandalwood, cardamom, iris, violet, "
    "ambrox, leather, papyrus, cedar. Need 0.1 g scale, lidded jar, "
    "funnel, dark bottle."
)

STEPS = [
    "1. Stir ambrox into alcohol in the jar until dissolved; keep from flame.",
    "2. Add sandalwood, cedar, papyrus, leather; swirl 1 min. Creamy "
    "woody-leather base leads.",
    "3. Add iris, violet, then cardamom last (bright spice on top); "
    "stir, add water.",
    "4. Seal, label date, store cool/dark; shake daily in week 1.",
    "5. Macerate 4 weeks; don't judge before week 3. Coffee-filter into "
    "dark bottle, rest 48 h.",
]

SAFETY = (
    "Patch test: dab inside elbow, wait 24 h before wider use; stop if "
    "redness, itching or burning. Avoid broken skin and eyes."
)


REQUIRED_NOTES = (
    "sandalwood", "cardamom", "iris", "violet",
    "ambrox", "leather", "papyrus", "cedar",
)
CARRIERS = ("perfumer's alcohol (190-proof)", "distilled water")


def build_recipe():
    total = round(sum(grams for _, grams in FORMULA), 10)
    assert total == 100.0, f"formula sums to {total} g, not 100 g"
    names = " ".join(name for name, _ in FORMULA)
    missing = [note for note in REQUIRED_NOTES if note not in names]
    assert not missing, f"formula is missing notes: {missing}"
    scent = sum(grams for name, grams in FORMULA if name not in CARRIERS)
    weighed = "; ".join(f"{name} {grams:.1f}g" for name, grams in FORMULA)
    lines = [TITLE, "", INTRO, "",
             f"Weigh: {weighed}. Total 100.0g ({scent:.0f}% scent).", ""]
    lines += STEPS
    lines += ["", SAFETY]
    return "\n".join(lines) + "\n"


def check_text(text):
    """Guard the brief: length cap, curing time and patch-test warning."""
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    for phrase in ("100 g", "Macerate 4 weeks", "Patch test", "24 h"):
        assert phrase in text, f"entry is missing: {phrase}"
    for note in REQUIRED_NOTES:
        assert note in text, f"entry never mentions {note}"


def main():
    text = build_recipe()
    check_text(text)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
