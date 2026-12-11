#!/usr/bin/env python3
"""Brutally honest 'Restart Required to Install Updates' popup."""

import os

POPUP = {
    "headline": "Restart required to install updates.",
    "body": "Your 40 unsaved tabs, your flow state, and your meeting in 3 minutes will all be gone.",
    "button": "Clicking 'later' only delays the inevitable by 5 minutes.",
}


ORDER = ("headline", "body", "button")


def popup_line():
    return " ".join(POPUP[key] for key in ORDER)


def main():
    line = popup_line()
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, cap 199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
