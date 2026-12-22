"""S14, Chapter 9, fig:wgt-atoms (sec:wgt-normal). A model of the top of a table: atoms in a square grid joined by
springs to their neighbours. A book lies on the middle of the top row. Under the book the top rows are pressed down,
the top row most, and the shift fades with depth and to the sides (a smooth bump, drawn much larger than it is). A
dashed line marks the top row without the book, and an arrow up from the book is the normal force of the table.
"""

import math

import numpy as np

from _s14_09a import book

from phb.figlib import figure, style
from phb.figlib import physics as ph

COLS, ROWS = 9, 4
D = 0.24                      # the spacing of the atoms
R = 0.04                      # the radius of an atom
DENT = 0.07                   # the shift of the middle atom of the top row
FN = 0.42                     # the length of the arrow of the normal force

ALT = ("Small balls in a square grid of nine columns and four rows, each joined to its neighbours by short zigzag "
       "springs. A book lies on the middle of the top row. Under the book the balls of the top rows sit a little "
       "lower and closer together, below a dashed line that marks the top row without the book. An arrow up from the "
       "book is marked normal force of the table.")


def shift(i, j):
    """The downward shift of the atom in column i, row j (row 0 at the top)."""
    mid = (COLS - 1) / 2
    d = max(abs(i - mid) - 1.0, 0.0)          # flat under the book, three atoms wide
    return DENT * math.exp(-(d / 1.3) ** 2) * (1 - j / ROWS) ** 1.5


@figure("s14-09-atoms", size=(4.2, 1.7), aspect="equal", alt=ALT)
def atoms(c):
    pts = {(i, j): np.array([i * D, -j * D - shift(i, j)]) for i in range(COLS) for j in range(ROWS)}
    for (i, j), p in pts.items():
        for q in ((i + 1, j), (i, j + 1)):
            if q in pts:
                ph.spring(c, tuple(p), tuple(pts[q]), coils=3, width=0.05, lead=0.04, color="muted")
    for p in pts.values():
        c.circle(tuple(p), R, color="ink", width=style.CTRL, fill="muted!45")
    c.path([(-0.1, R), ((COLS - 1) * D + 0.1, R)], color="muted", width=style.CTRL, dash="dashed")
    mid = (COLS - 1) / 2
    top = pts[(int(mid), 0)][1] + R
    b = book(c, ((COLS - 1) * D / 2, top), w=0.62, h=0.14)
    ph.force(c, tuple(b), (0.0, FN), kind="normal")
    c.text(tuple(b + (0.0, FN / 2)), "normal force of the table", pos="right", gap=4, color="series3")
