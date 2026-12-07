"""Contest entry for "47 Tabs, One Typo".

The brief: one line giving the funniest reason an AI agent opened 47
browser tabs to fix a single typo. My angle is the delegation chain —
every tab hands the problem to a deeper authority (docs, source, git
history), and the deepest authority of all delivers the verdict that
the typo was load-bearing, so all 47 tabs were research into a problem
nobody was allowed to solve. Forty-seven tabs of due diligence,
zero keystrokes of repair.
Running this writes the line to /output/entry.txt (UTF-8, with a
trailing newline) for the grader.
"""

import os

# The entry: one sentence, the whole escalation in a single breath,
# ending on the two words no agent wants to hear: load-bearing.
LINE = "I opened 47 tabs to fix one typo because the first tab said check the docs, the docs said check the source, the source said check the git history, and the git history said the typo was load-bearing."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    """Write text plus a newline to path, making parent folders first."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
