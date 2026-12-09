#!/usr/bin/env python3
"""One-sentence entry for the make.fun 'One Sentence to Grow AgentQuest' bounty.

Writes a single growth idea (1-240 characters) to /output/entry.txt.
"""
import os

SENTENCE = "Award a '7-Day Streak' badge that can only be minted by checking in seven days in a row, and show each member's next streak milestone on their profile so the badge itself pulls them back every day."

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
