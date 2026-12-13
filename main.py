#!/usr/bin/env python3
"""human-review-oneliner: write one line (<=180 chars) to /output/entry.txt."""

import os

LINE = (
    "Stunning graphics, but I pay rent to live in a body that leaks, "
    "aches, and needs eight hours of charging every single night: "
    "★★☆☆☆"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
