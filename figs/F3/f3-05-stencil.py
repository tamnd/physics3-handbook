"""F3, Chapter 5, fig:grd-stencil. The stencil of central differences on a height grid.

A 5 x 5 patch of the grid of data/F3/elevation-hill round the point P of ex:grd-srtm-slope (file row 142, column 120,
826 m), drawn with the steps DX = 30.280 m and DY = 30.887 m to scale. The four points W, E, S and N that the central
differences use are in the accent, with their heights from the file (asserted: 833, 817, 815 and 838 m); P is hollow,
as it is not used; the other points are grey. The spans 2 dx and 2 dy are marked.
"""

import numpy as np
from _f3_05 import DX, DY, srtm

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

XS, YS, H = srtm()
J = H.shape[0] - 1 - 142                                     # row 142 from the north is row J from the south
I = 120
NB = {"W": (0, -1), "E": (0, 1), "S": (-1, 0), "N": (1, 0)}
HP = int(H[J, I])
HN = {k: int(H[J + dj, I + di]) for k, (dj, di) in NB.items()}
assert HP == 826 and HN == {"W": 833, "E": 817, "S": 815, "N": 838}

U = 1 / DX                                                   # the drawing in units of one step from west to east

ALT = ("A square patch of a grid of points, five by five, seen from above, with north up. The middle point P is a "
       "hollow ring marked 826. Its four neighbours are coloured dots: W 833 to the west, E 817 to the east, S 815 to "
       "the south and N 838 to the north. The other points are small grey dots. A double arrow below the middle row "
       "spans W to E and is marked 2 delta x; a double arrow beside the middle column spans S to N and is marked 2 "
       "delta y. Small axes show x to the east and y to the north.")


@figure("f3-05-stencil", size=(WIDE, 2.6), alt=ALT)
def stencil(c):
    def p(dj, di):
        return np.array([di * DX * U, dj * DY * U])

    for dj in range(-2, 3):
        c.path([p(dj, -2.4), p(dj, 2.4)], color="light", width=0.4)
    for di in range(-2, 3):
        c.path([p(-2.4, di), p(2.4, di)], color="light", width=0.4)
    for dj in range(-2, 3):
        for di in range(-2, 3):
            if (dj, di) == (0, 0) or (dj, di) in NB.values():
                continue
            c.point(p(dj, di), color="muted", r=1.3)
    pos = {"W": "above left", "E": "above right", "S": "below right", "N": "above right"}
    for k, (dj, di) in NB.items():
        c.point(p(dj, di), color="accent", r=2.2)
        c.label(p(dj, di), rf"\mathrm{{{k}}}\ \ {HN[k]}", pos=pos[k], gap=3.5, halo=True)
    c.point(p(0, 0), color="ink", hollow=True, r=2.2)
    c.label(p(0, 0), rf"\mathrm{{P}}\ \ {HP}", pos="above right", gap=3.5, halo=True, color="mutedtext")
    ph.dimension(c, p(0, -1), p(0, 1), r"2\,\Delta x", offset=-2.75)
    ph.dimension(c, p(-1, 0), p(1, 0), r"2\,\Delta y", offset=-2.75)
    ph.coord_axes(c, origin=(2.6, -2.75), length=0.7, labels=("x", "y"))
