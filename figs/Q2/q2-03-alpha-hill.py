"""Q2, Chapter 3, fig:tnl-alpha-hill. The well and the electric hill for an alpha particle in polonium 212 and thorium
232, with r_1 = 1.46 fm A_d^(1/3) and Q from AME2020. The well is cut off at -10 MeV.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import E2, NUCLEI, hill  # noqa: E402

PO, TH = (84, 212), (90, 232)
TOPS = [2 * (k[0] - 2) * E2 / hill(*k)[0] for k in (PO, TH)]
assert [f"{t:.0f}" for t in TOPS] == ["27", "28"]
ALT = ("Two graphs of the potential energy against the distance from 0 to 70 femtometres, on the same scales. In "
       "each a well below zero ends in an upright wall at r 1, about 9, that reaches 27 or 28 megaelectronvolts. "
       "From there the curve falls slowly, as one over r. A dashed line shows the energy Q. The part of the hill "
       "above this line is grey. Panel a, polonium 212: the line is at 9 and the grey part ends at 26. Panel b, "
       "thorium 232: the line is at 4 and the grey part is higher and ends at 62.")


@figure("q2-03-alpha-hill", size=(FULL, 2.7), panels=2, alt=ALT)
def alpha_hill(a, b):
    for c, key, name in ((a, PO, "polonium 212"), (b, TH, "thorium 232")):
        q, (r1, r2, _, _) = NUCLEI[key][0], hill(*key)
        g = ph.Frame(c, (0, 70), (-10, 30), box=(0, 0, 4.5, 4.4))
        rs = [r1 * (70 / r1) ** (i / 150) for i in range(151)]
        us = [2 * (key[0] - 2) * E2 / r for r in rs]
        c.region([g(r1, q)] + [g(r, u) for r, u in zip(rs, us) if u > q] + [g(r2, q)], color="muted", k=0.65)
        g.axes("r", "U", "fm", "MeV", xticks=[0, 20, 40, 60], yticks=[-10, 0, 10, 20, 30], over=(0.12, 0.1))
        c.segment(g(0, 0), g(70, 0), color="muted", width=style.AXIS)
        c.path([g(0, -8), g(r1, -8), g(r1, us[0])] + [g(r, u) for r, u in zip(rs, us)], color="accent",
               width=style.CURVE)
        c.segment(g(0, q), g(70, q), color="ink", width=style.CTRL, dash="dashed")
        c.label(g(70, q), "Q", pos="right", gap=4)
        c.label(g(r1, 0), "r_1", pos="below right", gap=5)
        c.segment(g(r2, 0), g(r2, q), color="ink", width=style.AXIS, dash="dotted")
        c.label(g(r2, 0), "r_2", pos="below", gap=5)
        c.caption = name
