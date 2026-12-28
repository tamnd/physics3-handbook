"""Q2, Chapter 2, fig:sst-ex-odd-pair. The density of (psi_1 + psi_3)/sqrt(2) in a box at 0, T/4 and T/2
(exr:sst-odd-pair). In the middle it is 0, 2/a and 4/a (asserted).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

ALT = ("Three panels, each a density over a box from 0 to a, and each its own mirror image. At the start there are "
       "two humps, at one fifth and four fifths of the box, and zero in the middle. After a quarter of a period "
       "there are three humps, and the middle one is a little higher. After half a period one high narrow hump "
       "stands in the middle, with two low ones near the walls.")
WORDS = [r"$t = 0$", r"$t = T/4$", r"$t = T/2$"]


def density(x, s):
    p, q = box(1, x), box(3, x)
    return (p * p + q * q) / 2 + p * q * s


assert all(abs(density(0.5, s) - v) < 1e-9 for s, v in ((1, 0), (0, 2), (-1, 4)))


@figure("q2-02-ex-odd-pair", size=(FULL, 1.8), panels=3, share=True, alt=ALT)
def ex_odd_pair(*panels):
    for c, s, name in zip(panels, (1, 0, -1), WORDS):
        g = ph.Frame(c, (0, 1), (0, 4.4), box=(0, 0, 4.0, 2.6))
        ys = [density(i / 200, s) for i in range(201)]
        c.region([g(0, 0)] + [g(i / 200, y) for i, y in enumerate(ys)] + [g(1, 0)], color="accent", k=0.75)
        g.axes("x", r"|\Psi|^2" if s == 1 else "", "", "", xticks=[], yticks=[], over=(0.13, 0.05))
        c.segment(g(1, 0), g(1, 4.4), color="ink", width=style.AXIS)
        g.curve(([i / 200 for i in range(201)], ys), color="accent")
        c.label(g(0, 0), "0", pos="below", size="footnotesize")
        c.label(g(1, 0), "a", pos="below", size="footnotesize")
        c.caption = name
