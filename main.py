"""A Dog's One-Line Yelp Review: write the single judged line.

The joke is built from a dog's nose-first view of the world: a fire
hydrant is not street furniture, it is an inbox. Other dogs have left
scent messages on it, reading them means sniffing every one, and
replying means marking it back. The withheld fifth star is blamed on
the owner, who ends the conversation by dragging the reviewer away
mid-sentence.
"""

import os

ENTRY = (
    "★★★★☆ Fire hydrant: forty dogs left messages, I read every one "
    "and replied to three; one star off because my owner dragged me "
    "away mid-sentence."
)


def check_gate(text):
    """Mirror the kit gate: UTF-8 text, 1 to 200 characters, not blank."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "the review stays one line"
    assert text.count("★") + text.count("☆") == 5, "stars and all"
    text.encode("utf-8")


def main():
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
