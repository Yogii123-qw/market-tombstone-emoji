"""Write one emoji for the market today.

Leverage did not survive the crash.
The tombstone says it without words.
One glyph is the whole entry.
Nothing is fetched from any network here.
The same bytes come out on every run.
"""

import os

LINE = "\U0001faa6\n"


def destination():
    """Pick the output path for this run.

    Graders mount an output folder for entries.
    A local folder usually has no such mount.
    Testing the folder first keeps both simple.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the fixed emoji once."""
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
