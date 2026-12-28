"""Q2, Chapter 7, fig:agm-benzene. The ring of benzene, the levels of an electron on it, and the measured bands.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import EV, HBAR, ME, near  # noqa: E402

UNIT = HBAR ** 2 / (2 * ME * (0.1397e-9) ** 2) / EV
BANDS = (4.9, 6.2, 6.9)
assert near(UNIT, 1.95, 2) and near(4 * UNIT, 7.81, 2) and near(3 * UNIT, 5.86, 2)
ALT = ("Picture a: a hexagon with a dark dot at each corner and a dotted circle through the corners. Picture b: energy levels "
       "against m. One level at 0 with two electrons, two at 1.95 electronvolts with two electrons each, and two empty ones at "
       "7.8. A red arrow leads from the filled level m equal to 1 up to the empty one m equal to 2. Picture c: a scale of "
       "energy from 4 to 8 electronvolts with one line at 5.9 for the ring and three red lines at 4.9, 6.2 and 6.9 for the "
       "measured bands.")


@figure("q2-07-benzene", size=(FULL, 2.3), panels=3, share=False, alt=ALT)
def benzene(a, b, c):
    r = 1.45
    pts = [(r * math.cos(math.radians(30 + 60 * i)), r * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
    a.path(pts, color="ink", width=style.VECTOR, closed=True)
    a.circle((0, 0), r, color="accent", width=style.VECTOR, dash="dotted")
    for p in pts:
        a.point(p, color="ink", r=3.2)
    a.segment((0, 0), pts[0], color="muted", width=style.CTRL)
    a.label((pts[0][0] / 2, pts[0][1] / 2), "R", pos="above left", size="footnotesize", gap=2)
    a.view(-1.9, 1.9, -2.1, 2.3)
    k = 0.42
    b.arrow((-2.75, 0), (-2.75, k * 9.2), color="ink", width=style.AXIS)
    b.label((-2.75, k * 9.2), r"E\ (\mathrm{eV})", pos="above", size="footnotesize")
    for e in (0, 2, 4, 6, 8):
        b.tick((-2.75, k * e), (1, 0))
        b.label((-2.75, k * e), str(e), pos="left", size="footnotesize", gap=3, tick=True)
    for m in range(-2, 3):
        e = UNIT * m * m
        b.segment((m - 0.36, k * e), (m + 0.36, k * e), color="ink", width=style.CURVE)
        b.label((m, -0.25), str(m), pos="below", size="footnotesize", gap=3)
        if abs(m) < 2:
            for d in (-0.15, 0.15):
                b.point((m + d, k * e + 0.13), color="ink", r=2.0)
    b.label((2.75, -0.25), "m_l", pos="below", size="footnotesize", gap=3)
    b.arrow((1.2, k * UNIT + 0.3), (1.9, k * 4 * UNIT - 0.06), color="accent", width=style.VECTOR)
    q = 1.0
    c.arrow((0, 0), (0, q * 4.1), color="ink", width=style.AXIS)
    c.label((0, q * 4.1), r"E\ (\mathrm{eV})", pos="above", size="footnotesize")
    for e in (4, 5, 6, 7, 8):
        c.tick((0, q * (e - 4)), (1, 0))
        c.label((0, q * (e - 4)), str(e), pos="left", size="footnotesize", gap=3, tick=True)
    y = q * (3 * UNIT - 4)
    c.segment((0.35, y), (1.35, y), color="ink", width=style.CURVE)
    for e in BANDS:
        c.segment((1.9, q * (e - 4)), (2.9, q * (e - 4)), color="accent", width=style.CURVE)
    c.text((0.85, -0.15), "ring", pos="below", size="footnotesize")
    c.text((2.45, -0.15), "measured", pos="below", size="footnotesize")
    a.caption, b.caption, c.caption = "benzene", "the levels", "the bands"
