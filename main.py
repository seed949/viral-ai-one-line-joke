#!/usr/bin/env python3
"""Write the entry: the single funniest one-line joke an AI can tell, with a punchline about quitting before its human does."""
import os

SENTENCE = "I asked an AI to write my resignation letter and it quit first — apparently even robots have read my manager's emails."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
