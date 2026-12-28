"""Q1, Chapter 13, fig:sch-box-density. The density of the box states, L |psi_n|^2 = 2 sin^2(n pi x/L), for n = 1, 2
and 10, against the classical density 1/L (dashed). The program checks that each density is normalized and that the
mean over the box of L |psi_10|^2 is 1.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three panels side by side, each a graph of L times the absolute square of psi n against x over L, from 0 to "
       "1, with a dashed flat line at 1. Panel n equals 1: one hump with its peak of 2 in the middle. Panel n equals "
       "2: two humps with a zero in the middle. Panel n equals 10: ten narrow humps of equal height 2, whose average "
       "follows the dashed line.")

NS = (1, 2, 10)
M = 20000
for n in NS:
    assert abs(sum(2 * math.sin(n * math.pi * (i + 0.5) / M) ** 2 for i in range(M)) / M - 1) < 1e-9


@figure("q1-13-box-density", size=(FULL, 1.8), panels=3, share=False, alt=ALT)
def box_density(*panels):
    for c, n in zip(panels, NS, strict=True):
        g = ph.Frame(c, (0, 1), (0, 2.3), box=(0, 0, 1.6, 1.4))
        g.axes("x/L", r"L|\psi_n|^2", xticks=(0, 0.5, 1), yticks=(0, 1, 2), grid=False)
        g.curve(lambda x: 1.0, 0, 1, color="ink", width=style.CTRL, dash="dashed", n=2)
        g.curve(lambda x, n=n: 2 * math.sin(n * math.pi * x) ** 2, 0, 1, color="accent", width=style.CURVE,
                n=100 * n + 200)
        c.caption = f"$n = {n}$"
