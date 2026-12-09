"""A Dog's One-Line Yelp Review, v3: write the single judged line.

Thesis: to a dog, the best seat in the house is under the toddler's
high chair, because food falls there. Peas, toast, and once a
perfect meatball rain down, so the five stars are a weather rating
and the last clause is the forecast: best weather in the house.
Chosen by internal duel (DUEL.md) over the v2 automatic-feeder
line after that entry fell to #645 in round 2.
"""

import os

ENTRY = (
    "★★★★★ Toddler's high chair: rains peas, toast, and once a "
    "perfect meatball; best weather in the house."
)


def check_gate(text):
    """Mirror the kit gate: UTF-8 text, 1 to 200 characters, not blank."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert text == text.strip(), "no padding around the review"
    assert text.count("★") + text.count("☆") == 5, "stars and all"
    text.encode("utf-8")


def main():
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
