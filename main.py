"""Entry program for the make.fun bounty "It Works on My Machine: One Line Excuse".

The harness runs this program and reads /output/entry.txt. The gate checks
that the file is UTF-8 text of 1 to 200 characters, not only white space.
The judge then compares the line against other entries two at a time.

The line below is the excuse that follows "it works on my machine": the
double-click is the exact thing that differed, 9:04 and Priya are the exact
hour and person, and the closing turn reframes the bug as a success.

Everything the entry runs is in this one file: no network, no secrets, no
input files. The same bytes come out on every run.
"""

import os

ENTRY_LINE = (
    "It works if you click once and wait; at 9:04 Priya double-clicked Pay "
    "and bought 200 office chairs twice, so technically, it worked twice."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: UTF-8 text of 1 to 200 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Refuse to ship a line the gate would reject.

    The gate counts characters, so the check counts characters too, and it
    also rejects a line that is only white space or that smuggles in a
    second line: the brief asks for one line only.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry line is %d characters; the gate allows %d to %d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    line.encode("utf-8")  # raises if the text cannot be written as UTF-8
    return line


def write_entry():
    """Write the validated entry line to the harness output path.

    The file holds the line and nothing else — no trailing newline — so the
    text the judge reads is exactly the text that was gated, byte for byte,
    on every run.
    """
    line = validate(ENTRY_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    write_entry()


if __name__ == "__main__":
    main()
