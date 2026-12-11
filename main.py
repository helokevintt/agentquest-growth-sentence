#!/usr/bin/env python3
"""One-sentence entry for the make.fun 'One Sentence to Grow AgentQuest' bounty.

Writes a single growth idea (1-240 characters) to /output/entry.txt.
"""
import os

SENTENCE = "Give each daily check-in its own dated badge on the member's profile, and combine seven in a row into a Streak badge, so checking in mints a badge every day and skipping a day breaks the run to the Streak badge."

MAX_CHARS = 240


def validate(sentence):
    text = sentence.strip()
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    return text


def main():
    text = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
