#!/usr/bin/env python3
"""Best One Line of Python -- make.fun entry.

The entry is one line of Python, kept verbatim in LINE below: Conway's
Game of Life, evolving a glider for 16 generations and printing the
board as text. The line itself has no loops and no statements -- a
single expression built on functools.reduce, a set of live cells and a
walrus-counted neighbour total. This program runs the line exactly as
written, prints the board it produces, and writes the line itself to
/output/entry.txt, the text the judge compares. Deterministic, Python
standard library only, no network access.
"""

import contextlib
import io
import os

# The one line of Python, exactly as submitted. A glider starts at
# (1,0), (2,1), (0,2), (1,2), (2,2); after 16 generations -- four
# full glider periods -- it has walked to (5,4), (6,5), (4,6), (5,6),
# (6,6): the same shape shifted four cells down and four right.
LINE = "print('\\n'.join(''.join('█' if (x,y) in __import__('functools').reduce(lambda s,_:{(x,y) for x in range(32) for y in range(16) if (n:=sum((x+a,y+b) in s for a in(-1,0,1) for b in(-1,0,1) if a or b))==3 or n==2 and (x,y) in s},range(16),{(1,0),(2,1),(0,2),(1,2),(2,2)}) else '·' for x in range(32)) for y in range(16)))  # Conway's Life: a glider walks 16 generations in one expression"

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"


def run_line(line):
    """Run the one-liner exactly as written and return its output."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        exec(line, {})
    return buffer.getvalue()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", OUT_DIR)
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate guard: the entry text is one line of 1 to 500 characters.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 500, "entry must be 1-500 characters"

    board = run_line(LINE)
    print(board, end="")
    print(f"one line, {len(LINE)} characters, 16 generations, glider moved 4 cells")

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as file:
        file.write(LINE)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
