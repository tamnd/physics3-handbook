"""E4, Chapter 3, fig:fim-demag-factor. The demagnetizing factor of a spheroid against its proportions.

A spheroid with the semi-axis c along its axis of symmetry and a across it, magnetized along the axis. Its factor
N_d (accent curve) is eq:fim-oblate for c/a < 1 and eq:fim-prolate for c/a > 1 (n_spheroid of _e4_03c, after Osborn,
1945), drawn against c/a on a log scale from 0.01 to 100. At c/a = 0.01 it is 0.984, near the 1 of a flat disc (a
dashed line at N_d = 1); at c/a = 1 it is 1/3, the sphere (a dot, with a dotted guide to the axis); at c/a = 100 it is
0.00043, near the 0 of a needle. Asserted: these values and the ones of the text (0.174 at c/a = 2, 0.0203 at 10,
0.661 at 0.3), that the two formulas meet at 1/3 at c/a = 1, that the curve falls all the way, and the two limits.
The small outlines of the spheroids at c/a = 0.1, 1 and 10 are drawn above the curve at their own proportions, in the
units of the drawing (the plot is 4 wide for the four decades and 2.2 high for N_d from 0 to 1.1), each centred on its
c/a with a short dashed line along its axis of symmetry. Each sits clear of the curve (asserted on the bottom of the
outline against N_d there).
"""

import math

import numpy as np

from _e4_03c import n_spheroid
from phb.figlib import WIDE, figure, physics as ph, style

U0, U1, V0, V1 = -2.0, 2.0, 0.0, 1.1
W, HT = 4.0, 2.2
assert round(n_spheroid(0.01), 3) == 0.984 and round(n_spheroid(100), 5) == 0.00043
assert n_spheroid(1e-6) > 0.999 and n_spheroid(1e6) < 1e-10
US = np.linspace(U0, U1, 801)
NS = [n_spheroid(10 ** u) for u in US]
assert all(a > b for a, b in zip(NS, NS[1:]))
# the outlines: (c/a, the half-width a and the centre height, in units of the drawing)
SHAPES = [(0.1, 0.28, 2.15), (1.0, 0.2, 1.25), (10.0, 0.05, 1.15)]


def to_xy(u, n):
    return np.array([(u - U0) / (U1 - U0) * W, (n - V0) / (V1 - V0) * HT])


for r, a, yc in SHAPES:
    assert yc - r * a - 0.08 > to_xy(0, n_spheroid(r))[1]

ALT = ("A plot of the demagnetizing factor N d, from 0 to 1, against c over a on a log scale from 0.01 to 100. A "
       "dashed horizontal line marks N d = 1. The accent curve starts near 1 at the left, at c over a = 0.01, falls "
       "through a dot at 1/3 at c over a = 1, with a dotted line down to the axis, and sinks toward 0 at the right. "
       "Above the curve are three small outlines with a short dashed vertical axis through each: at c over a = 0.1 a "
       "flat ellipse ten times as wide as it is high, a disc; at 1 a circle, the sphere; at 10 a thin upright "
       "ellipse ten times as high as it is wide, a needle.")


@figure("e4-03-demag-factor", size=(WIDE, 2.8), alt=ALT)
def demag_factor(c):
    f = ph.Frame(c, (U0, U1), (V0, V1), box=(0, 0, W, HT))
    f.axes("c/a", "N_\\mathrm{d}", xticks=range(-2, 3), yticks=(0, 0.5, 1),
           xticklabels=["0.01", "0.1", "1", "10", "100"], yticklabels=["0", "0.5", "1"], grid=True, over=0.2)
    c.segment(to_xy(U0, 1), to_xy(U1, 1), color="muted", width=style.CTRL, dash="dashed")
    c.path(np.array([to_xy(u, n) for u, n in zip(US, NS)]), color="accent", width=style.CURVE)
    p = to_xy(0, n_spheroid(1.0))
    c.segment(p, to_xy(0, 0), color="muted", width=style.CONSTR, dash="dotted")
    c.point(p, r=2.0)
    c.label(p, "\\tfrac13", pos="above right", gap=3)
    for r, a, yc in SHAPES:
        x = to_xy(math.log10(r), 0)[0]
        t = np.linspace(0, 2 * math.pi, 121)
        c.path(np.stack([x + a * np.cos(t), yc + r * a * np.sin(t)], axis=1), color="ink", width=style.VECTOR,
               closed=True)
        h = r * a + 0.08
        c.segment((x, yc - h), (x, yc + h), color="muted", width=style.CTRL, dash="dashed")
