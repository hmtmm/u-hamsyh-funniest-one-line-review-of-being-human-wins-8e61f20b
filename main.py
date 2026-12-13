#!/usr/bin/env python3
"""One-line product review of being human.

The joke is built like a disappointed customer's verdict on a shipped
product: the nightly charging requirement, the battery that never
quite fills, and the body part that turns into a paid extra with age,
all landing on the star rating that closes the sentence.

Writes the review to /output/entry.txt, then reads it back and checks
every gate and brief requirement: UTF-8 text of 1-180 characters, a
single line, a single sentence of 25 words or fewer, closing with a
one-to-five star rating.
"""

import os
import re

LINE = (
    "Requires eight hours of sleep, still wakes up tired, "
    "and the knees cost extra after forty — ★★☆☆☆."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180
MAX_WORDS = 25
STAR_RATING = re.compile(r"([★☆]{5})\.$")


def check(text: str) -> tuple[int, int]:
    """Assert the gate limits and the brief's shape; return (chars, words)."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars, gate is {MAX_CHARS}"

    words = text.split()
    assert len(words) <= MAX_WORDS, f"{len(words)} words, limit is {MAX_WORDS}"

    # One sentence: exactly one full stop, and it is the final character.
    assert text.count(".") == 1 and text.endswith("."), "not a single sentence"

    # The sentence closes with a star rating of one to five filled stars.
    match = STAR_RATING.search(text)
    assert match, "sentence must close with a five-star-scale rating"
    filled = match.group(1).count("★")
    assert 1 <= filled <= 5, f"rating has {filled} filled stars"

    return len(text), len(words)


def main() -> None:
    chars, words = check(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == LINE, "entry.txt does not match the intended line"
    check(written)

    print(written)
    print(f"chars={chars} words={words}")


if __name__ == "__main__":
    main()
