"""Q1, Chapter 13, fig:sch-box-sloshing. The density of the sum (psi_1 e^{-i E_1 t/hbar} + psi_2 e^{-i E_2 t/hbar})/
sqrt 2, eq:sch-two-density, in units of 1/L: sin^2(pi u) + sin^2(2 pi u) + 2 sin(pi u) sin(2 pi u) cos(2 pi t/T)
with T = h/(E_2 - E_1), at t = 0, T/4, T/2, 3T/4 and T. The dot marks the mean position, eq:sch-two-mean,
<x>/L = 1/2 - (16/(9 pi^2)) cos(2 pi t/T). The program checks the normalization and the mean against the formula.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Five panels side by side, labelled t equals 0, T over 4, T over 2, 3 T over 4 and T. Each is a graph of a "
       "density against x from 0 to L, with a dot on the axis at the mean position. At 0 the density has a large hump "
       "on the left and a small one on the right, and the dot is at 0.32 L. At T over 4 and 3 T over 4 the density is "
       "symmetric with a dip in the middle, and the dot is at one half. At T over 2 the large hump is on the right and "
       "the dot is at 0.68 L. At T the picture is the same as at 0.")

TIMES = ((0.0, "t = 0"), (0.25, "t = T/4"), (0.5, "t = T/2"), (0.75, "t = 3T/4"), (1.0, "t = T"))


def dens(u, f):
    s1, s2 = math.sin(math.pi * u), math.sin(2 * math.pi * u)
    return s1 * s1 + s2 * s2 + 2 * s1 * s2 * math.cos(2 * math.pi * f)


def mean(f):
    return 0.5 - 16 / (9 * math.pi ** 2) * math.cos(2 * math.pi * f)


M = 20000
for f, _ in TIMES:
    tot = sum(dens((i + 0.5) / M, f) for i in range(M)) / M
    mx = sum((i + 0.5) / M * dens((i + 0.5) / M, f) for i in range(M)) / M
    assert abs(tot - 1) < 1e-9 and abs(mx - mean(f)) < 1e-8
assert f"{mean(0):.2f}" == "0.32" and f"{mean(0.5):.2f}" == "0.68"


@figure("q1-13-box-sloshing", size=(FULL, 1.5), panels=5, share=False, alt=ALT)
def box_sloshing(*panels):
    for c, (f, cap) in zip(panels, TIMES, strict=True):
        g = ph.Frame(c, (0, 1), (0, 3.3), box=(0, 0, 1.3, 1.3))
        g.axes("x", "", xticks=(0, 1), yticks=(), xticklabels=("0", "L"), grid=False)
        g.curve(lambda u, f=f: dens(u, f), 0, 1, color="accent", width=style.CURVE, n=300)
        c.point(g(mean(f), 0), color="ink", r=2.2)
        c.caption = f"${cap}$"
