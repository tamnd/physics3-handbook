"""F4, Chapter 10, fig:bsl-exr-sector. The 120° slice of exr:bsl-sector and its lowest mode.

The slice of the unit disc between ph = 0 and ph = 2 pi/3, turned so that it stands upright about the vertical. The
mode J_{3/2}(j r) sin(3 ph/2) with j = 4.4934 (asserted) is up over the whole slice: a tint of accent, with its
contours at 0.25, 0.5 and 0.75 of the crest; the crest (dot) at r = 0.548 (asserted), ph = pi/3. The radius a on
one straight edge and the angle 120° at the corner: a small arc inside, clear of the lowest contour, and the
number under the corner, outside the slice.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph


def j32(x):
    x = np.asarray(x, float)
    return np.sqrt(2 / (math.pi * x)) * (np.sin(x) / x - np.cos(x))


lo, hi = 4.0, 4.6
for _ in range(60):
    m = 0.5 * (lo + hi)
    lo, hi = (m, hi) if j32(m) * j32(lo) > 0 else (lo, m)
J = 0.5 * (lo + hi)
assert round(J, 4) == 4.4934
RR = np.linspace(1e-3, 1, 20001)
RC = float(RR[np.argmax(j32(J * RR))])
TOP = float(j32(J * RC))
assert round(RC, 3) == 0.548
TURN = math.pi / 6


def u(x, y):
    r, t = math.hypot(x, y), math.atan2(y, x) - TURN
    if r >= 1 or r < 1e-6 or t <= 0 or t >= 2 * math.pi / 3:
        return 0.0
    return float(j32(J * r)) * math.sin(1.5 * t) / TOP


T = np.linspace(TURN, TURN + 2 * math.pi / 3, 121)
EDGE = [(0.0, 0.0)] + [(math.cos(t), math.sin(t)) for t in T]

ALT = ("A slice of a disc with a corner of 120 degrees at the bottom, standing upright, its curved edge at the top. "
       "The whole slice is shaded: its lowest mode is up everywhere. Three nested oval contours sit around a dot, the "
       "crest, a little over halfway from the corner to the arc along the middle line. The radius a is marked on "
       "one straight edge and the angle of 120 degrees at the corner.")


@figure("f4-10-exr-sector", size=(WIDE, 1.9), alt=ALT)
def sector(c):
    c.path(EDGE, color=None, closed=True, fill=tint("accent", 0.75), layer=1)
    for lev in (0.25, 0.5, 0.75):
        for line in ph.contour(u, (-0.9, 0.9, 0.0, 1.0), lev, n=140):
            c.path(line, color="accent", width=style.CTRL)
    c.path(EDGE, color="ink", width=style.CURVE, closed=True)
    c.point((RC * math.cos(math.pi / 2), RC * math.sin(math.pi / 2)), color="ink", r=1.8)
    e = (math.cos(TURN), math.sin(TURN))
    c.label((0.5 * e[0], 0.5 * e[1]), "a", pos="below right", size="small", gap=2)
    c.arc((0.0, 0.0), 0.11, math.degrees(TURN), math.degrees(TURN) + 120, color="ink", width=style.CTRL)
    c.label((0.0, 0.0), "120^\\circ", pos="below", size="small", gap=3)
