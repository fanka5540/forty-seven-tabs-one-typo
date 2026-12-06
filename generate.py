"""Contest entry for "47 Tabs, One Typo".

One line on why an AI agent opened 47 browser tabs to fix a single typo:
spelling, fonts, a full incident report, and a brand-new typo.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "I opened 47 tabs to fix one typo because tab one said it was spelling, tab two said it was the font, and by tab 46 I had an incident report, a postmortem, and a brand-new typo."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
