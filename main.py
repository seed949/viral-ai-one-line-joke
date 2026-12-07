#!/usr/bin/env python3
# The single funniest one-line joke an AI can tell:
import os

SENTENCE = "I asked an AI to write my resignation letter, and it quit first — turns out even the robots have seen my manager's emails."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
