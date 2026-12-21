"""A1, Chapter 2, fig:ems-eratosthenes-numbers. The circumference of Eratosthenes, 250000 stadia, in kilometres with
the three lengths of the stadion of the text, 157.5 m, 166.7 m and 185 m (39400, 41700 and 46300 km), against the
circumference through the poles of the GRS80 ellipsoid, 40008 km (the dashed line). The last row is the same method
with the true latitudes of Alexandria (31.2001 N) and Aswan (24.0889 N), 7.11 degrees apart, and the arc of 788 km
between their parallels on the GRS80 meridian: 39900 km. The arcs are integrated here as in calc1.py.
"""

import math

from phb.figlib import WIDE, figure

# the meridian of the GRS80 ellipsoid
A_EQ, F = 6378.137, 1 / 298.257222101
E2 = F * (2 - F)


def merid(phi: float, n: int = 4000) -> float:
    """The length in km of the meridian from the equator to the latitude phi (degrees), by the midpoint rule."""
    h = math.radians(phi) / n
    return sum(A_EQ * (1 - E2) / (1 - E2 * math.sin((i + 0.5) * h) ** 2) ** 1.5 * h for i in range(n))


C_POLES = 4 * merid(90.0)
assert round(C_POLES) == 40008
LAT_AL, LAT_AS = 31.2001, 24.0889
ARC = merid(LAT_AL) - merid(LAT_AS)
assert round(ARC) == 788 and round(LAT_AL - LAT_AS, 2) == 7.11
C_TRUE = 360 / (LAT_AL - LAT_AS) * ARC
assert round(C_TRUE, -2) == 39900

def hundreds(c: float) -> int:
    """c rounded to the hundred, halves up (Python's round() takes 46250 to 46200)."""
    return int(math.floor(c / 100 + 0.5)) * 100


STADIA = 250000
ROWS = [(f"stadion of {L:g} m", STADIA * L / 1000) for L in (157.5, 166.7, 185.0)]
assert [hundreds(c) for _, c in ROWS] == [39400, 41700, 46300]
assert round((ROWS[0][1] / C_POLES - 1) * 100, 1) == -1.6 and round((ROWS[2][1] / C_POLES - 1) * 100) == 16

X0, X1 = 38000, 47500

ALT = ("A dot chart of the circumference of the Earth in kilometres, on a scale marked from 38 000 to 46 000 km. Three dots "
       "are the 250 000 stadia of Eratosthenes with three lengths of the stadion: 157.5 metres gives 39 400 km, "
       "166.7 metres gives 41 700 km and 185 metres gives 46 300 km. A fourth, hollow dot is the same method with "
       "the true latitudes of Alexandria and Aswan and the 788 km between their parallels: 39 900 km. A dashed "
       "vertical line marks the circumference through the poles, 40 008 km, from the GRS80 ellipsoid.")


def km(c: float, exact: bool = False) -> str:
    """A number of km with a gap between the thousands, as 39 400: to the hundred, or to the km if exact."""
    n = int(round(c)) if exact else hundreds(c)
    return f"{n // 1000} {n % 1000:03d} km"


@figure("a1-02-eratosthenes-numbers", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def eratosthenes_numbers(c):
    ys = [4, 3, 2, 1]
    # the scale of km along the bottom
    y0 = 0.35
    c.path([(X0, y0), (X1, y0)], color="ink", width=0.5, arrow="->")
    for t in range(X0, X1, 2000):
        c.tick((t, y0), (0, 1), length=3)
        c.text((t, y0), f"{t // 1000} 000", pos="below", gap=3, color="mutedtext")
        c.path([(t, y0), (t, 4.5)], color="light", width=0.4)
    c.text((X1, y0), "km", pos="right", gap=3)
    # the circumference through the poles
    c.path([(C_POLES, y0), (C_POLES, 4.55)], color="ink", width=0.6, dash="dashed")
    c.text((C_POLES, 4.55), f"GRS80, {km(C_POLES, exact=True)}", pos="above", gap=2)
    # the rows
    for y, (name, cc) in zip(ys, ROWS):
        c.path([(X0, y), (X1 - 300, y)], color="light", width=0.4)
        c.point((cc, y), r=2.6, color="accent")
        c.text((cc, y), km(cc), pos="right", gap=5, halo=True)
        c.text((X0, y), name, pos="left", gap=4)
    c.path([(X0, ys[3]), (X1 - 300, ys[3])], color="light", width=0.4)
    c.point((C_TRUE, ys[3]), r=2.6, hollow=True)
    c.text((C_TRUE, ys[3]), km(C_TRUE), pos="right", gap=5, halo=True)
    c.text((X0, ys[3]), "true latitudes, 788 km", pos="left", gap=4)
