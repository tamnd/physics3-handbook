"""F3, Chapter 5, fig:grd-exr-grid. The 3 x 3 grid of heights of exr:grd-hill-grid, in metres, with a step of 25 m.

The rows from north to south are 142 148 151, 130 137 141 and 118 125 131, each from west to east. The middle point
is a ring and its four neighbours are dots in the accent; the corners are grey. The step of 25 m is marked, and small
axes show x to the east and y to the north. No difference is drawn: the exercise asks for them.
"""

import numpy as np

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ROWS = [[142, 148, 151], [130, 137, 141], [118, 125, 131]]      # from north to south, each from west to east
NEXT = {(0, 1), (1, 0), (1, 2), (2, 1)}

ALT = ("A grid of nine points, three by three, seen from above with north up, 25 metres apart, each with its height in "
       "metres. The north row reads 142, 148 and 151; the middle row 130, 137 and 141; the south row 118, 125 and 131, "
       "each from west to east. The middle point, 137, is a ring, and its four neighbours, 148, 130, 141 and 125, are "
       "coloured dots. A double arrow marks the step of 25 metres, and small axes show x to the east and y to the "
       "north.")


@figure("f3-05-exr-grid", size=(HALF, 2.0), alt=ALT)
def grid(c):
    for k in range(3):
        c.path([(-0.3, k), (2.3, k)], color="light", width=style.GRID)
        c.path([(k, -0.3), (k, 2.3)], color="light", width=style.GRID)
    for r, row in enumerate(ROWS):
        for col, h in enumerate(row):
            p = np.array([col, 2 - r], float)
            if (r, col) == (1, 1):
                c.point(p, color="accent", hollow=True, r=2.4)
            elif (r, col) in NEXT:
                c.point(p, color="accent", r=2.2)
            else:
                c.point(p, color="muted", r=1.6)
            c.label(p, f"{h}", pos="above right", gap=2.5, halo=True)
    ph.dimension(c, (0, 0), (1, 0), r"25\ \mathrm{m}", offset=-0.35)
    ph.coord_axes(c, origin=(2.7, 0.0), length=0.5, labels=("x", "y"))
