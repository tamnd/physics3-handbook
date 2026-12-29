"""Q2, Chapter 12, fig:vwk-avoid. The density of the second electron of helium for a given place of the first one.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import near, tones  # noqa: E402

FIRST = (0.6, 0.0)
BOX = (-2.6, 2.6, -2.2, 2.2)


def round_cloud(x, y):
    return math.exp(-2 * 1.6875 * math.hypot(x, y))


def shy_cloud(x, y):
    d = math.hypot(x - FIRST[0], y - FIRST[1])
    return math.exp(-2 * 1.85 * math.hypot(x, y)) * (1 + 0.366 * d) ** 2 / (1 + 0.366 * 0.6) ** 2


GREY = [(at, "ink", k) for at, k in ((0.004, 0.93), (0.015, 0.84), (0.05, 0.72), (0.14, 0.58), (0.3, 0.42), (0.6, 0.25))]
assert near(shy_cloud(0, 0), 1, 1e-9) and shy_cloud(-0.6, 0) > 1.3 * shy_cloud(0.6, 0)
ALT = ("Two clouds around a nucleus, darker in the middle, with a red point for the first electron to the right of the nucleus. Picture a: the cloud of "
       "the second electron is round. Picture b: the cloud is drawn out to the left, away from the red point, and it is thinner on "
       "the right side.")


@figure("q2-12-avoid", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def avoid(a, b):
    for c, rho, name in ((a, round_cloud, "one free number"), (b, shy_cloud, "with the distance")):
        tones(c, rho, BOX, GREY)
        c.point((0, 0), color="ink", r=1.4)
        c.point(FIRST, color="accent", r=2.4)
        c.view(-2.6, 2.6, -2.1, 2.0)
        c.caption = name
    a.segment((1.3, -1.9), (2.3, -1.9), color="ink", width=style.VECTOR)
    a.label((1.8, -1.9), "a_0", pos="above", gap=3)
