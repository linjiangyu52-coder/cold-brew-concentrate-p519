#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt.

Design choices, aimed at repeatability for a home brewer:
- Round weighed parts (80g coffee to 480g water, exactly 1:6) so a
  kitchen scale reproduces the ratio every time.
- A fridge steep instead of a counter steep: cold slows extraction,
  which widens the timing window before bitterness creeps in.
- Two-stage filtering (strain, then paper) to strip the bitter oils
  and fines a mesh alone leaves behind.
- A 1:1 dilution over ice, because melting ice keeps diluting the
  glass after serving.
- One short stir at the start and none after: agitation late in the
  steep knocks bitter fines loose.

The text is validated against the 180-character cap and for every
required element before it is written.
"""

import os

COFFEE_G = 80
WATER_G = 480
RATIO = WATER_G // COFFEE_G
STEEP_HOURS = 14
DILUTION = "1:1"

RECIPE = (
    f"{COFFEE_G}g coarse coffee (sugar-grit) + {WATER_G}g cold water "
    f"(1:{RATIO}) in jar; stir 10s, lid on, fridge {STEEP_HOURS}h. "
    "Strain, paper-filter out bitter oils; "
    f"dilute {DILUTION} over ice. Secret: stir once only."
)

REQUIRED_TOKENS = (
    "80g",          # exact coffee grams
    "480g",         # exact water grams
    "coarse",       # grind cue
    "sugar-grit",   # grind cue a home brewer can see
    "14h",          # steep time
    "1:1",          # dilution ratio
    "bitter",       # the anti-bitterness secret
    "Secret",
)


def validate(text):
    if not 1 <= len(text) <= 180:
        raise ValueError(f"recipe is {len(text)} chars, cap is 180")
    missing = [token for token in REQUIRED_TOKENS if token not in text]
    if missing:
        raise ValueError(f"recipe is missing: {', '.join(missing)}")
    return text


def main():
    text = validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
