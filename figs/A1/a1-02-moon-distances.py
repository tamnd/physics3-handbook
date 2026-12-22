"""A1, Chapter 2, fig:ems-moon-distances. The distance of the Moon in radii of the Earth: the ranges of Hipparchus in
his first book (71 to 83) and in his second book (62 to 72 2/3, mean 67 1/3), as reconstructed by Toomer
(toomer1974); Ptolemy, 59 (ptolemy1998); and the range of the true distance over 2026 and 2027 with the modern mean,
60.27 radii.

The true range is the least and the largest distance of the Moon in the run "year" of JPL Horizons (every 6 hours,
geocentric), each refined by a parabola through the three samples about it: 356 648 km and 406 603 km, or 55.92
and 63.75 radii of 6378.137 km. The mean is 384 400 km, 60.27 radii.
"""

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

ROWS = k.horizons("year")
D = np.array([r["moon_dist"] for r in ROWS]) * k.AU


def vertex(i: int) -> float:
    """The extreme value of the parabola through the samples i - 1, i, i + 1."""
    a, b, c = D[i - 1], D[i], D[i + 1]
    return b - (a - c) ** 2 / (8 * (a - 2 * b + c))


i0, i1 = int(np.argmin(D)), int(np.argmax(D))
LO, HI = vertex(i0) / k.R_EQ, vertex(i1) / k.R_EQ
MEAN = k.D_MOON / k.R_EQ
assert abs(vertex(i0) - 356650) < 10 and abs(vertex(i1) - 406600) < 10     # the distances of section 5
assert round(LO, 1) == 55.9 and abs(HI - 63.75) < 0.005 and round(MEAN, 2) == 60.27

H1 = (71.0, 83.0)
H2 = (62.0, 72 + 2 / 3, 67 + 1 / 3)
PTOLEMY = 59.0
X0, X1 = 50, 90

ALT = ("A horizontal scale of the distance of the Moon in radii of the Earth, from 50 to 90. A shaded band from 55.9 "
       "to 63.8 is the range of the true distance over 2026 and 2027 from JPL Horizons, with a dashed line at the "
       "mean, 60.27. Above it, three rows: Hipparchus, first book, a bar from 71 to 83; Hipparchus, second book, a "
       "bar from 62 to 72 and two thirds with a dot at the mean, 67 and one third; and Ptolemy, a dot at 59. "
       "Ptolemy and the second book of Hipparchus overlap the true range; the first book lies beyond it.")


@figure("a1-02-moon-distances", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def moon_distances(c):
    y0, ytop = 0.0, 3.6
    c.region([(LO, y0), (HI, y0), (HI, ytop), (LO, ytop)], color="accent", k=0.85)
    c.segment((MEAN, y0), (MEAN, ytop), color="accent", width=style.VECTOR, dash="dashed")
    for x in range(X0, X1 + 1, 10):
        c.path([(x, y0), (x, ytop)], color="light", width=style.GRID, layer=0)
    c.path([(X0, y0), (X1 + 1.5, y0)], color="ink", width=style.AXIS, arrow="->")
    for x in range(X0, X1 + 1, 5):
        c.tick((x, y0), (0, 1))
        c.label((x, y0), str(x), pos="below", gap=2.6, tick=True)
    c.label((X1 + 1.5, y0), r"d_M/R_E", pos="right", gap=2)
    # the rows
    rows = [(3.0, "Hipparchus, first book"), (2.0, "Hipparchus, second book"), (1.0, "Ptolemy")]
    for y, (lo, hi) in ((3.0, H1), (2.0, H2[:2])):
        c.path([(lo, y), (hi, y)], color="ink", width=1.6)
        for x in (lo, hi):
            c.tick((x, y), (1, 0), length=5, width=style.VECTOR)
    c.point((H2[2], 2.0), r=2.4)
    c.point((PTOLEMY, 1.0), r=2.4)
    c.text((77.0, 3.0), rows[0][1], pos="above", gap=3)
    c.text((67.0, 2.0), rows[1][1], pos="above", gap=3, halo=True)
    c.text((PTOLEMY, 1.0), rows[2][1], pos="left", gap=4, halo=True)
    c.label((H2[2], 2.0), r"67\tfrac{1}{3}", pos="below", gap=3, halo=True)
    c.text(((LO + HI) / 2 + 4.5, 0.42), "true, 2026 and 2027", pos="right", gap=0, color="accent")
    c.label((MEAN, ytop), "60.27", pos="above", gap=2, color="accent")
