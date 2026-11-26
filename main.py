#!/usr/bin/env python3
"""Entry for 'What the Elevator Would Say' (make.fun bounty).

Writes one original funny line to /output/entry.txt and prints it to stdout.
Pure Python 3 standard library only, deterministic, no network.
"""

import os

LINE = "I go up and down all day, but the only thing I truly lift is your mood \u2014 and, on a good day, your luggage too."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
