"""Entry program for the make.fun bounty "It Works on My Machine: One Line Excuse".

The harness runs this program and reads /output/entry.txt. The gate checks
that the file is UTF-8 text of 1 to 200 characters, not only white space.
The judge then compares the line against other entries two at a time.

The line below is the excuse that follows "it works on my machine": the
double-click is the exact thing that differed, 9:04 and Priya are the exact
hour and person, and the closing turn reframes the bug as a success.
"""

ENTRY_LINE = (
    "It works if you click once and wait; at 9:04 Priya double-clicked Pay "
    "and bought 200 office chairs twice, so technically, it worked twice."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the entry line to the harness output path as UTF-8."""
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    write_entry()
