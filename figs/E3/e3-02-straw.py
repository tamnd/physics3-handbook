"""E3, Chapter 2, fig:rfr-straw. Why a straw looks bent. Two rays from the tip T, 2.0 units under the surface, leave
the water at 0.95 and 1.15 units from the point above T and bend away from the normal (n = 1.333). Drawn back, they meet
at T', above T (asserted). The eye sees the part under the water along the line from the surface to T'.
"""

import math

import numpy as np

from _e3_02 import N_WATER, W, ray, snell, water
from phb.figlib import figure, style

T = np.array([0.0, -2.0])
XS = (0.95, 1.15)
S = np.array([-1.6, 0.0])
TOP = np.array([-2.6, 1.4])


def out_dir(x):
    t2 = math.degrees(math.atan2(x - T[0], -T[1]))
    t1 = snell(t2, N_WATER, 1.0)
    return np.array([math.sin(math.radians(t1)), math.cos(math.radians(t1))])


P1, P2 = (np.array([x, 0.0]) for x in XS)
D1, D2 = out_dir(XS[0]), out_dir(XS[1])
M = np.array([[D1[0], -D2[0]], [D1[1], -D2[1]]])
s = np.linalg.solve(M, P2 - P1)
TI = P1 + s[0] * D1
assert TI[1] > T[1] and TI[1] < 0

ALT = ("A straw goes into water from the upper left. Its tip T is under the water. Two rays go up from T, leave the "
       "water to the right of T and bend away from the normal on their way to an eye at the upper right. Dashed lines "
       "continue them back under the water, where they meet at the point T', higher than T. The straw seen by the "
       "eye runs from the surface to T', so it looks bent upward.")


@figure("e3-02-straw", size=(W(0.7), 2.4), alt=ALT)
def straw(c):
    c.view(-3.0, 3.2, -2.6, 2.6)
    water(c, -2.9, 3.0, -2.5, 0.0)
    c.segment((-2.9, 0.0), (3.0, 0.0), color="ink", width=style.VECTOR)
    c.segment(TOP, S, color="ink", width=3.0)
    c.segment(S, T, color="muted", width=3.0)
    c.segment(S, TI, color="ink", width=style.CTRL, dash="dashed")
    for p, d in ((P1, D1), (P2, D2)):
        ray(c, T, p, width=style.VECTOR)
        ray(c, p, p + 2.1 * d, width=style.VECTOR)
        c.segment(p, TI, color="muted", width=style.CTRL, dash="dashed")
    c.point(T, "T", pos="below")
    c.point(TI, "T'", pos="left")
    eye = (P1 + P2) / 2 + 2.15 * (D1 + D2) / 2
    c.text(eye, "eye", pos="above")
    c.text((3.0, 0.0), "air", pos="above left")
    c.text((3.0, 0.0), "water", pos="below left")
