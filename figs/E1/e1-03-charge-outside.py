"""E1, Chapter 3, fig:gau-charge-outside. A point charge outside a closed curve. Of its 48 straight field lines, the
ones that hit the curve enter it and leave it again: the counts in and out are computed (assert) and equal. A thin cone
from the charge cuts the curve twice, in the same solid angle, once inward and once outward."""

import math

import numpy as np
from _e1_03 import blob, charge, crossings, draw_lines, gauss_curve, radial

from phb.figlib import WIDE, figure, style

QPOS = (-2.4, -0.3)
CURVE = blob((0.9, 0.1), 1.15, bumps=((0.14, 2, 0.5), (0.07, 3, 0.2)), n=720)
PATHS = radial(QPOS, 48, 0.16, 7.0, offset=0.5)
OUT, IN, P_OUT, P_IN = crossings(PATHS, CURVE)
assert OUT == IN > 0
BOX = (-2.9, 2.6, -1.6, 1.7)
HIT = [p for p in PATHS if crossings([p], CURVE)[0] > 0]
CONE = (math.radians(3.0), math.radians(8.5))

ALT = ("A positive charge on the left, outside a dashed closed curve on the right. The straight field lines that "
       "reach the curve enter it on its left side and leave it on its right side, as many out as in. A thin cone "
       "from the charge cuts a small patch where it enters and a larger patch where it leaves.")


def cut(a):
    """The two points where the ray from the charge at angle a crosses the curve."""
    u = np.array([math.cos(a), math.sin(a)])
    ray = np.array([QPOS + 0.2 * u, QPOS + 7.0 * u])
    _, _, po, pi = crossings([ray], CURVE)
    return pi[0], po[0]


@figure("e1-03-charge-outside", size=(WIDE, 2.4), alt=ALT)
def outside(c):
    c.view(*BOX)
    miss = [p for p in PATHS if not any(p is h for h in HIT)]
    draw_lines(c, miss, color="muted", width=style.CONSTR, heads=(), clip=BOX)
    draw_lines(c, HIT, color="ink", width=0.6, heads=(0.2,), clip=BOX)
    gauss_curve(c, CURVE, "S", at=CURVE[180], pos="above")
    i0, o0 = cut(CONE[0])
    i1, o1 = cut(CONE[1])
    q = np.array(QPOS)
    c.region([q, o0, o1], color="accent", k=0.8)
    c.path([i0, i1], color="accent", width=2.0)
    c.path([o0, o1], color="accent", width=2.0)
    c.label(0.5 * (i0 + i1), r"\mathrm{d}A_1", pos="above left", color="accent", halo=True)
    c.label(0.5 * (o0 + o1), r"\mathrm{d}A_2", pos="above right", color="accent", halo=True)
    for p in P_IN:
        c.point(p, color="ink", r=1.4)
    for p in P_OUT:
        c.point(p, color="accent", r=1.4)
    charge(c, QPOS, 1, r=0.15, label="q", pos="below")
