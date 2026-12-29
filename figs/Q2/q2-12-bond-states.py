"""Q2, Chapter 12, fig:vwk-bond-states. The sum and the difference of two atomic states along the line through both protons.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import ion, near  # noqa: E402

R = 2.5
S = ion(R)[2]


def one(x, at):
    return math.exp(-abs(x - at)) / math.sqrt(math.pi)


def mix(x, sign):
    return (one(x, -R / 2) + sign * one(x, R / 2)) / math.sqrt(2 * (1 + sign * S))


def mean(x):
    return (one(x, -R / 2) ** 2 + one(x, R / 2) ** 2) / 2


assert near(mix(0, 1) ** 2 / mean(0), 1.37, 0.005) and near(mix(0, -1), 0, 1e-12) and near(S, 0.4583, 5e-5)
XS = sorted({-4 + 0.05 * i for i in range(161)} | {-R / 2, R / 2})
ALT = ("Picture a: wave functions along the line through two protons at minus 1.25 and 1.25 Bohr radii. The red sum has two sharp tips and stays high "
       "between them. The black difference is positive at the left proton, zero in the middle and negative at the right one. Picture b: "
       "the densities. In the middle the red curve lies above the grey one, and the black curve is zero.")


@figure("q2-12-bond-states", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def states(a, b):
    f = ph.Frame(a, (-4, 4), (-0.6, 0.6), box=(0, 0, 4.0, 3.2))
    f.axes("x/a_0", r"\psi", "", "", xticks=(-4, -2, 0, 2, 4), yticks=(-0.5, 0, 0.5), over=(0.25, 0.2))
    for at, s in ((-R / 2, 1), (R / 2, 1)):
        a.path([f(x, s * one(x, at)) for x in XS], color="muted", width=style.AXIS)
    a.path([f(x, mix(x, -1)) for x in XS], color="ink", width=style.CURVE)
    a.curve([f(x, mix(x, 1)) for x in XS])
    a.label(f(2.6, mix(2.6, 1)), r"\psi_+", pos="above right", color="accent", gap=3)
    a.label(f(2.4, mix(2.4, -1)), r"\psi_-", pos="below right", gap=3)
    g = ph.Frame(b, (-4, 4), (0, 0.3), box=(0, 0, 4.0, 3.2))
    g.axes("x/a_0", r"|\psi|^2", "", "a_0^{-3}", xticks=(-4, -2, 0, 2, 4), yticks=(0, 0.1, 0.2, 0.3), over=(0.25, 0.2))
    b.path([g(x, mean(x)) for x in XS], color="muted", width=style.CURVE)
    b.path([g(x, mix(x, -1) ** 2) for x in XS], color="ink", width=style.CURVE)
    b.curve([g(x, mix(x, 1) ** 2) for x in XS])
    for c, h, y in ((a, f, -0.6), (b, g, 0)):
        for x in (-R / 2, R / 2):
            c.point(h(x, 0 if c is a else y), color="ink", r=2.2)
    a.caption, b.caption = "the wave functions", "the densities"
