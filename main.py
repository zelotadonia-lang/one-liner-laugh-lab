#!/usr/bin/env python3
"""One-Liner Laugh Lab entry: writes a single funny line to /output/entry.txt."""
import os

# Two beats: the fridge locks the ice cream (beat 1), then escalates by
# emailing the wife (beat 2). Winner of a 12-candidate blind tournament.
LINE = "I told my smart fridge I was on a diet, so it locked the ice cream and emailed my wife."

def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
