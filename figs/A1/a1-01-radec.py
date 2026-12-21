"""A1, Chapter 1, fig:sky-radec. The right ascension alpha and the declination delta of a star X on the celestial
sphere. The great circle through the poles P, P' and X meets the celestial equator at F; delta is the arc FX, north
from the equator, and alpha is the arc from the vernal equinox V to F, east along the equator.

The sphere is drawn in the equator frame: x toward V, z toward the north celestial pole, and alpha growing from x
toward y, which is east. The star is at alpha = 60 degrees (4 h) and delta = 35 degrees.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

RA, DEC = 60.0, 35.0
r, d = math.radians(RA), math.radians(DEC)
X = np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])
F = np.array([math.cos(r), math.sin(r), 0.0])
V = np.array([1.0, 0.0, 0.0])
P = np.array([0.0, 0.0, 1.0])
assert abs(math.degrees(math.acos(X @ F)) - DEC) < 1e-9 and abs(math.degrees(math.acos(V @ F)) - RA) < 1e-9
assert abs(RA / 15 - 4.0) < 1e-12


def great(u, v, n=60):
    w = math.acos(float(np.clip(u @ v, -1, 1)))
    t = np.linspace(0, 1, n)[:, None]
    return (np.sin((1 - t) * w) * u + np.sin(t * w) * v) / math.sin(w)


ALT = ("A sphere seen from outside, with the north celestial pole P at the top and the south celestial pole P' at "
       "the bottom, joined by the axis. The celestial equator is a dashed circle round the middle, with the vernal "
       "equinox V on it. A star X is in the upper half. The great circle from P through X meets the equator at F. "
       "The arc from F up to X is the declination delta. The arc along the equator from V east to F is the right "
       "ascension alpha, here 60 degrees, or 4 hours.")


@figure("a1-01-radec", size=(WIDE, 2.9), view=(25, 18), alt=ALT)
def radec(c):
    o = np.zeros(3)
    k.outline(c)
    k.front_back(c, k.circle3(o, P, 1.0, 361), dash="dashed")             # the celestial equator
    c.segment(-P, P, color="ink", width=k.CIRCLE)
    # the hour circle through P, X and F, on to P'
    k.front_back(c, np.vstack([great(P, F), great(F, -P)]), color="ink", width=k.CIRCLE)
    for q in (V, F, X):
        c.segment(o, q, color="muted", width=0.4, dash="dashed")
    # the arcs: alpha from V east to F, delta from F north to X
    c.path(great(V, F), color="accent", width=1.4, arrow="->")
    c.path(great(F, X), color="accent", width=1.4)
    c.label(great(V, F)[30], r"\alpha", pos="below", gap=3.5, color="accent", halo=True)
    c.label(great(F, X)[30], r"\delta", pos="right", gap=3, color="accent")
    k.star(c, X, 1.0)
    c.label(X, "X", pos="above right", gap=3.5)
    for q, name, pos in ((o, "O", "left"), (P, "P", "above"), (-P, "P'", "below"), (V, "V", "below left"),
                         (F, "F", "below right")):
        c.point(q, r=1.6)
        c.label(q, name, pos=pos, gap=6 if name in ("P", "P'") else 2.2)       # the poles: clear of the outline
    e = k.circle3(o, P, 1.0, 361)
    left = e[np.argmin(c.P(e)[:, 0])]
    c.segment(c.P(left), (-1.45, -0.55), color="muted", width=0.4)
    c.text((-1.45, -0.55), "celestial equator", pos="left", gap=1.5)
    c.text(c.P(great(V, F)[45]) + (0.35, -0.32), "east", color="accent")
