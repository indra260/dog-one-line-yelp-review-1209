"""A Dog's One-Line Yelp Review, v2: write the single judged line.

Thesis: to a dog, whoever controls breakfast controls the household.
The automatic feeder never delays, never lies about a meal already
eaten, and so it outranks the owner, who is demoted to the one job
the machine cannot do: walkies. The five stars are the promotion
ceremony, and the last clause is the demotion notice.
"""

import os

ENTRY = (
    "★★★★★ Automatic feeder: breakfast drops at 6:00 sharp and never "
    "says 'you just ate'; my owner has been demoted to walkies."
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
