"""F3, Chapter 5, fig:grd-exr-step. The heights round the two points of exr:grd-srtm-step, with their stencils.

The part of the grid of data/F3/elevation-hill from file row 131 to 148 and column 113 to 149 (rows counted from the
north), drawn in metres from the first point, as grey bands with contour lines every 20 m. The first point is at file
row 142, column 120 (826 m, the point P of ex:grd-srtm-slope) and the second at row 137, column 142 (693 m), both
asserted. Round each, the four points that the central differences use for steps of k = 1, 2 and 4 grid points, with
one mark for each k. No height and no slope is written: the exercise asks for them.
"""

import numpy as np
from _f3_05 import DX, DY, shade, srtm

from phb.figlib import WIDE, figure, style

XS, YS, H = srtm()
NR = H.shape[0]


def j_of(row):                                              # file row (from the north) to the row of H (from the south)
    return NR - 1 - row


POINTS = {"first point": (142, 120), "second point": (137, 142)}
assert H[j_of(142), 120] == 826 and H[j_of(137), 142] == 693
R0, R1, C0, C1 = 131, 148, 113, 149
ROWS = np.arange(R0, R1 + 1)
COLS = np.arange(C0, C1 + 1)


def xy(row, col):
    """The place of a grid point in the drawing, in units of 100 m, from the first point (x east, y north)."""
    return np.array([(col - 120) * DX, (142 - row) * DY]) / 100


xs = (COLS - 120) * DX / 100
ys = np.sort((142 - ROWS) * DY / 100)
F = np.array([[H[j_of(r), col] for col in COLS] for r in sorted(ROWS, reverse=True)], float)
GRID = (xs, ys, F)
LEVELS = list(range(int(F.min() // 20 + 1) * 20, int(F.max() // 20) * 20 + 1, 20))   # every 20 m over the patch
MARK = {1: dict(color="accent", r=2.0), 2: dict(color="ink", r=1.8), 4: dict(color="ink", r=2.2, hollow=True)}

ALT = ("A map of a part of a hillside, about 1.1 kilometres from west to east and 0.55 kilometres from south to north, "
       "with north up, shaded in grey, darker where the ground is higher, toward the upper left. "
       "Contour lines every 20 "
       "metres run across it, irregular and close together. Two points are marked with large rings: the first point "
       "on the left and the second point on the right, a little higher on the map. Round each ring, four marks of each "
       "kind sit to the north, south, east and west, at 1, 2 and 4 grid points from it: coloured dots for a step of "
       "1, small dark dots for a step of 2, and dark rings for a step of 4. A legend below the map gives the marks.")


@figure("f3-05-exr-step", size=(WIDE, 2.45), alt=ALT)
def step(c):
    shade(c, GRID, LEVELS, light=0.95, dark=0.5, width=style.CONSTR)
    x0, x1, y0, y1 = xs[0], xs[-1], ys[0], ys[-1]
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, closed=True)
    for name, (row, col) in POINTS.items():
        for k, mk in MARK.items():
            for dr, dc in ((-k, 0), (k, 0), (0, -k), (0, k)):
                c.point(xy(row + dr, col + dc), **mk)
        p = xy(row, col)
        c.point(p, color="ink", hollow=True, r=3.4)
        c.text(p + (0.35, 0.35), name, pos="above right", size="footnotesize", halo=True)
    yl = y0 - 0.9
    for n, (k, mk) in enumerate(MARK.items()):
        q = np.array([x0 + 1.0 + 3.4 * n, yl])
        c.point(q, **mk)
        c.label(q, rf"k = {k}", pos="right", size="footnotesize", gap=3.0)
    c.path([(x1 - 1.0, yl), (x1, yl)], color="ink", width=style.VECTOR)
    c.label((x1 - 0.5, yl), r"100\ \mathrm{m}", pos="above", size="footnotesize", gap=2.0)
