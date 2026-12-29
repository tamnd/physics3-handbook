"""Q2, Chapter 11, fig:ptb-stark-clouds. The densities of the right states of n = 2 in an electric field along z.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near, tones  # noqa: E402

BOX = (-11.0, 11.0, -11.0, 11.0)


def low(x, z):
    r = math.hypot(x, z)
    return (2 - r + z) ** 2 * math.exp(-r)


def high(x, z):
    return low(x, -z)


def side(x, z):
    return x * x * math.exp(-math.hypot(x, z))


def mean():
    """The mean of z in the state that goes down, in a0."""
    total = top = 0.0
    for i in range(400):
        r = (i + 0.5) * 0.1
        for j in range(100):
            z = r * ((j + 0.5) / 50 - 1)
            f = (2 - r + z) ** 2 * math.exp(-r) * r * r
            total, top = total + f, top + f * z
    return top / total


assert near(mean(), -3, 0.01), mean()
STEPS = [(at, "ink", k) for at, k in ((0.01, 0.92), (0.04, 0.82), (0.1, 0.7), (0.25, 0.56), (0.45, 0.42), (0.7, 0.28))]
ALT = ("Three clouds around a proton. Picture a: a small dark spot at the proton and a large cloud shaped like a crescent below it, with a white "
       "curve between them. Picture b: the same picture upside down. Picture c: two equal clouds, left and right of the "
       "proton, and nothing on the vertical line through it. An arrow beside picture a points up and stands for the field.")


@figure("q2-11-stark-clouds", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def clouds(a, b, c):
    for p, rho, name in ((a, low, "goes down"), (b, high, "goes up"), (c, side, "does not move")):
        tones(p, rho, BOX, STEPS, 150)
        p.point((0, 0), color="accent", r=1.6)
        p.view(-11.5, 11.5, -11, 11)
        p.caption = name
    a.arrow((-10, 1.5), (-10, 8), color="ink", width=style.VECTOR)
    a.label((-10, 8), r"\mathcal{E}", pos="above", gap=3)
    b.segment((4.5, -9.5), (9.5, -9.5), color="ink", width=style.VECTOR)
    b.label((7, -9.5), "5a_0", pos="above", gap=3)
