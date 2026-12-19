"""E1, Chapter 3, fig:gau-closed-sign. A closed surface (its cross-section) in a uniform field. The outward normal is
drawn at 14 points of the curve. Where E has a part along the outward normal the flux is positive (the field leaves),
where it has a part against it the flux is negative (the field enters). Each field line enters once and leaves once
(the counts are computed: assert), and the sum of E.n dA round the curve is zero to the accuracy of the sum."""

import math

import numpy as np
from _e1_03 import blob, crossings

from phb.figlib import WIDE, figure, style

CURVE = blob((0, 0), 1.25, bumps=((0.18, 2, 0.6), (0.08, 3, 2.0)), n=720)
YS = [-1.6 + 0.4 * i for i in range(9)]
PATHS = [np.array([(-3.0, y), (3.0, y)]) for y in YS]
OUT, IN, P_OUT, P_IN = crossings(PATHS, CURVE)
assert OUT == IN and OUT >= 5


def normals(curve):
    d = np.roll(curve, -1, axis=0) - np.roll(curve, 1, axis=0)
    nrm = np.stack([d[:, 1], -d[:, 0]], axis=1)
    return nrm / np.linalg.norm(nrm, axis=1)[:, None]


NRM = normals(CURVE)
STEP = np.roll(CURVE, -1, axis=0) - CURVE
FLUX = float(STEP[:, 1].sum())                # E = (1, 0): E.n ds = dy on each step of the counterclockwise curve
assert abs(FLUX) < 1e-6

ALT = ("The cross-section of a closed surface in a uniform field that points to the right. Arrows of the outward "
       "normal stand on the curve. On the right side the field leaves and the flux is positive; on the left side it "
       "enters and the flux is negative. Each field line enters once and leaves once, so the total flux is zero.")


@figure("e1-03-closed-sign", size=(WIDE, 2.4), alt=ALT)
def closed(c):
    for y in YS:
        c.path([(-2.9, y), (2.9, y)], color="ink", width=style.CTRL)
        c.arrow((-2.6, y), (-2.4, y), color="ink", width=style.CTRL)
        c.arrow((2.4, y), (2.6, y), color="ink", width=style.CTRL)
    m = len(CURVE)
    pos = NRM[:, 0] > 0
    start = 0
    for i in range(1, m + 1):
        if i == m or pos[i % m] != pos[start]:
            piece = CURVE[start:i + 1] if i < m else np.vstack([CURVE[start:], CURVE[:1]])
            c.path(piece, color="accent" if pos[start] else "ink", width=1.6)
            start = i
    for k in range(14):
        i = int(k * m / 14 + 10)
        p = CURVE[i]
        c.arrow(p, p + 0.42 * NRM[i], color="accent" if NRM[i, 0] > 0 else "ink", width=style.VECTOR)
    for p in P_OUT:
        c.point(p, color="accent", r=1.5)
    for p in P_IN:
        c.point(p, color="ink", r=1.5)
    c.label((2.9, YS[-1]), r"\mathbf{E}", pos="below left", gap=4)
    c.text((1.75, -2.05), "leaves: flux > 0", pos="center", color="accent")
    c.text((-1.75, -2.05), "enters: flux < 0", pos="center", color="ink")
