"""E1, Chapter 7, fig:mag-crossed-fields. Cycloids in crossed fields, computed.

E = E y (up), B = B z (out of the page), E = B = 1. A charge from rest drifts along E x B = +x with the mean speed
E/B = 1, on a cycloid of height 2 m E/(|q| B^2). The positive charge has q/m = 1 (height 2); the negative charge has
q/m = -4, a quarter of the mass (height 0.5), and its arches go down. Paths from the Boris method.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_07 import boris, dots

E = np.array([0.0, 1.0, 0.0])
B = np.array([0.0, 0.0, 1.0])
TMAX = 4 * math.pi
POS, _ = boris(1.0, E, B, np.zeros(3), np.zeros(3), dt=0.002, n=int(TMAX / 0.002))
NEG0 = np.array([0.0, -0.8, 0.0])
NEG, _ = boris(-4.0, E, B, NEG0, np.zeros(3), dt=0.0005, n=int(TMAX / 0.0005))
assert abs(POS[:, 1].max() - 2.0) < 1e-3 and abs(NEG[:, 1].min() - (NEG0[1] - 0.5)) < 1e-3
assert abs(POS[-1, 0] - TMAX) < 1e-2         # the drift speed E/B = 1

ALT = ("A field E points up and a field B out of the page, shown by dots. A positive charge starts at rest and "
       "moves on a row of large arches above its start, like the path of a point on a rolling wheel. A negative "
       "charge of smaller mass starts at rest lower down and moves on a row of small arches that hang down. Both "
       "drift to the right with the same mean speed.")


@figure("e1-07-crossed-fields", size=(FULL * 0.9, 1.75), alt=ALT)
def crossed(c):
    dots(c, 0.5, 12.5, -1.0, 2.0, step=1.0, r=0.9)
    c.curve(POS[::10, :2], color="accent", width=style.CURVE)
    c.curve(NEG[::20, :2], color="ink", width=style.VECTOR)
    c.point((0, 0), r=2.2)
    c.point(NEG0[:2], r=2.2)
    c.label((0, 0), "+", pos="left", color="accent")
    c.label(NEG0[:2], "-", pos="left")
    c.arrow((-1.2, -0.6), (-1.2, 1.0), color="ink", width=style.VECTOR, label=r"\mathbf{E}", pos="left")
    c.label((12.5, 2.0), r"\mathbf{B}", pos="right", color="accent")
    c.arrow((9.0, -1.55), (12.0, -1.55), color="ink", width=style.VECTOR,
            label=r"\mathbf{E}\times\mathbf{B}", pos="right")
