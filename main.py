"""One emoji for the market today.

The tape just buried leveraged longs.
A hard down day left little standing.
Bounces kept failing under old support.
Thin weekend books made moves uglier.
One symbol says the whole mood plainly.
No words are needed beside the mark.
Nothing is fetched while this runs.
No account or key is needed here.
Every run writes the exact same bytes.
The gate file is the only output.
A trailing newline ends the line.
The glyph is written as a unicode escape.
"""

import os

MARK = "\U0001faa6\n"


def output_path():
    """Return where the gate file belongs.

    A mounted output folder wins when present.
    Otherwise the current folder is used.
    That keeps local runs simple to inspect.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the single emoji, then stop."""
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MARK)


if __name__ == "__main__":
    main()
