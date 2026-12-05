#!/usr/bin/env python3
"""Moon restaurant review entry: writes one sentence to /output/entry.txt.

Deterministic: the same line every run, no input, no network.
"""

import os

LINE = "Three stars: the room is a silent grey crater, the service is a recorded message from Houston, and the $4,000 bill for a glass of water that arrived frozen still feels fair — nowhere else on Earth is this quiet."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
