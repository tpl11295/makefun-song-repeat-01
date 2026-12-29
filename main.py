#!/usr/bin/env python3
"""Entry for "The Song on Repeat in Your Headphones the Longest" (make.fun).

One line, inside the 1-200 character gate. The mechanism is play-count
proof plus lyric-as-advice: a counted number of plays (1,437) shows the
loop is real, and the quoted lyric -- "slow down, you crazy child" -- is
both the part you hear instantly and the reason the song never left the
loop. An honest voice, no review-speak, no hype: the song is framed as
the only advice the entrant ever actually took.
"""

import os
import sys

SONG = "Billy Joel's 'Vienna'"
LYRIC = "'slow down, you crazy child'"
PLAYS = 1437
SEP = "\u2014"  # em dash separating the plays, the song, and the verdict


def compose():
    """Build the single entry line from its counted plays and lyric."""
    return (
        f"{PLAYS:,} plays and counting: {SONG} {SEP} {LYRIC} {SEP} "
        "the only advice I've ever actually taken."
    )


def check_gate(line):
    """Enforce the bounty gate: one line, 1-200 characters, UTF-8."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded")
    if len(line) < 1 or len(line) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def entry_path():
    """Resolve the output file path from $OUTPUT_DIR."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def emit(line):
    """Write the finished line to $OUTPUT_DIR/entry.txt."""
    with open(entry_path(), "w", encoding="utf-8") as f:
        f.write(line)


def main():
    line = check_gate(compose())
    emit(line)
    print("wrote %d chars" % len(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
