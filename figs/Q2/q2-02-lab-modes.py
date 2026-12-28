"""Q2, Chapter 2, fig:sst-lab-modes. The pressure along the two pipes in the two resonances, with the hole of 6.4 mm:
cos(pi x/L) in the even pattern and cos(kx) with kL = 3.83, the upper peak at 698 Hz, in the odd one.
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02b import PIPE, V  # noqa: E402

UP = 2 * math.pi * 698 / V * PIPE
assert f"{UP:.2f}" == "3.83"
ALT = ("Two panels, each with two pipes end to end, a wall with a hole between them, and a curve of the "
       "pressure. In panel a the curve starts high at the left end, falls through zero in the middle of the "
       "first pipe to its lowest value at the wall, and rises the same way in the second pipe. In panel b the "
       "curve starts high at the left end and is low at the wall. On the other side of the wall it starts high "
       "and falls to its lowest value at the right end. Two arrows point through the hole from the high to the "
       "low side.")


@figure("q2-02-lab-modes", size=(FULL, 1.8), panels=2, share=True, alt=ALT)
def lab_modes(a, b):
    for c, kl, s in ((a, math.pi, 1), (b, UP, -1)):
        g = ph.Frame(c, (0, 2), (-1.25, 1.25), box=(0, 0, 5.0, 2.4))
        for y in (-1.25, 1.25):
            c.segment(g(0, y), g(2, y), color="ink", width=style.CURVE)
        for x in (0, 2):
            c.segment(g(x, -1.25), g(x, 1.25), color="ink", width=style.CURVE)
        for y0, y1 in ((-1.25, -0.2), (0.2, 1.25)):
            c.segment(g(1, y0), g(1, y1), color="ink", width=style.CURVE)
        c.segment(g(0, 0), g(1.0 if s > 0 else 0.8, 0), color="muted", width=style.CTRL, dash="dotted")
        c.segment(g(1.0 if s > 0 else 1.2, 0), g(2, 0), color="muted", width=style.CTRL, dash="dotted")
        g.curve(lambda x, kl=kl: math.cos(kl * x), 0, 0.995, color="accent")
        g.curve(lambda x, kl=kl, s=s: s * math.cos(kl * (2 - x)), 1.005, 2, color="accent")
        if s < 0:
            c.arrow(g(1.18, 0), g(0.82, 0), color="ink", width=style.CURVE)
        c.label(g(0, 1.0), "p", pos="left", gap=4)
    a.caption, b.caption = "even", "odd"
