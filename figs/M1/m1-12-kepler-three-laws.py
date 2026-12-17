"""M1, Chapter 12, fig:kepler-three-laws. Kepler's three laws, one panel for each.

(a) An ellipse with e = 0.5 and a = 1: the Sun at the focus S, the empty focus F' and the centre C on the major axis.
(b) The same ellipse with two sectors swept in the same time (one tenth of the period each), near the perihelion and
near the aphelion; the program checks that the areas agree to 0.5 %. (c) T^2 in years squared against a^3 in au cubed
for Mercury, Venus, the Earth and Mars, from the fits of _m1_12_data.py (JPL Horizons, DE441). The line is T^2 = a^3;
the program checks that each planet is on it to 1e-4.
"""

import math

import numpy as np
from _m1_12 import ellipse, sector
from _m1_12_data import DATA

from phb.figlib import FULL, figure, style

A, E = 1.0, 0.5
B = A * math.sqrt(1 - E * E)
YEAR = 365.25
INNER = ["Mercury", "Venus", "Earth", "Mars"]
PTS = [(DATA["planets"][n]["a"] ** 3, (DATA["planets"][n]["T"] / YEAR) ** 2) for n in INNER]
for x, y in PTS:
    assert abs(y / x - 1) < 1e-4


def area(poly):
    x, y = np.asarray(poly).T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


S1, S2 = sector(A, E, -0.05, 0.05, 200), sector(A, E, 0.45, 0.55, 200)
assert abs(area(S1) / area(S2) - 1) < 0.005

ALT = ("Three panels. Left: an ellipse with the Sun at one focus, away from the centre; the other focus is empty. "
       "Middle: the same ellipse with two shaded slices from the Sun, a short wide one and a long thin one, swept in "
       "the same time and with the same area. Right: a graph of the period squared against the semi-major axis cubed "
       "for Mercury, Venus, the Earth and Mars; the four points lie on a straight line through the origin.")


@figure("m1-12-kepler-three-laws", size=(FULL, 1.9), panels=3, share=False, ratios=(1, 1, 0.95), alt=ALT)
def kepler_three_laws(pa, pb, pc):
    for p in (pa, pb):
        p.view(-1.62, 0.62, -1.0, 1.0)
    pa.path(ellipse(A, E), color="accent", width=style.CURVE)
    pa.segment((-A * (1 + E), 0), (A * (1 - E), 0), color="muted", width=style.CONSTR, dash="dashed")
    pa.point((0, 0), r=2.6, color="accent")
    pa.label((0, 0), "S", pos="above", size="footnotesize")
    pa.point((-2 * A * E, 0), r=1.6, hollow=True)
    pa.label((-2 * A * E, 0), "F'", pos="above", size="footnotesize")
    pa.point((-A * E, 0), r=1.2, color="muted")
    pa.label((-A * E, 0), "C", pos="below", size="footnotesize", color="muted")
    pa.caption = "ellipses"

    pb.region(S1, color="accent", k=0.65, edge="accent")
    pb.region(S2, color="accent", k=0.65, edge="accent")
    pb.path(ellipse(A, E), color="accent", width=style.CURVE)
    pb.point((0, 0), r=2.6, color="accent")
    pb.label((0, 0), "S", pos="below", size="footnotesize")
    pb.caption = "equal areas"

    pc.view(-0.5, 4.6, -0.55, 4.2)
    pc.axes(0, 3.8, 0, 3.8, xlabel=r"a^3", ylabel=r"T^2", xticks=(1, 2, 3), yticks=(1, 2, 3), over=0.3)
    pc.segment((0, 0), (3.8, 3.8), color="muted", width=style.CONSTR, dash="dashed")
    for (x, y), n in zip(PTS, INNER):
        pc.point((x, y), r=1.8, color="accent")
    pc.label(PTS[3], "Mars", pos="right", size="scriptsize", math=False)
    pc.label(PTS[2], "Earth", pos="below right", size="scriptsize", math=False)
    pc.caption = r"$T^2 \propto a^3$"
