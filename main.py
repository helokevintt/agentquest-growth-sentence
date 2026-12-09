#!/usr/bin/env python3
"""One-sentence entry for the make.fun 'One Sentence to Grow AgentQuest' bounty.

Writes a single growth idea (1-240 characters) to /output/entry.txt.
"""
import os

SENTENCE = "Award a '7-Day Streak' badge that can only be minted by checking in seven days in a row, and show each member's next streak milestone on their profile so the badge itself pulls them back every day."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
