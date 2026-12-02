#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Entry for make.fun's "Adulthood, Reviewed in One Sentence" bounty:
a one-sentence product review of being an adult, at most 25 words.
"""

SENTENCE = (
    "★★☆☆☆ — Adulthood: you pay rent for a home you're too tired "
    "to enjoy, then buy things to cope with the job paying for them."
)


MAX_WORDS = 25


def word_count(sentence: str) -> int:
    """Count the words in the entry sentence, splitting on whitespace."""
    return len(sentence.split())


def main() -> None:
    # The bounty caps the review at 25 words; refuse to print an
    # over-long sentence rather than hand in an invalid entry.
    assert word_count(SENTENCE) <= MAX_WORDS, "entry sentence exceeds 25 words"
    print(SENTENCE)


if __name__ == "__main__":
    main()
