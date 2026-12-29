"""R1, Chapter 11, fig:emr-boost. The fields in a frame that moves across a magnetic field.

In S there is a uniform field B along z and no electric field. A frame S' moves at beta c along x. By
eq:emr-transform it has B' = gamma B and E'/c = gamma beta B (along y). The curves run over beta from 0 to 0.95: the
upper is B'/B = gamma, the accent is E'/(cB) = gamma beta. The dotted line marks B'/B = 1. The vertical line at
beta = 0.6 meets them at 1.25 and 0.75, and 1.25^2 - 0.75^2 = 1.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def gam(b: float) -> float:
    return 1 / math.sqrt(1 - b * b)


assert abs(gam(0.6) - 1.25) < 1e-12 and abs(0.6 * gam(0.6) - 0.75) < 1e-12
assert abs(gam(0.6) ** 2 - (0.6 * gam(0.6)) ** 2 - 1) < 1e-12

ALT = ("A graph against beta, from 0 to 0.95 across and from 0 to 3.5 up, in units of B. The upper curve, B prime, "
       "starts at 1 and rises slowly, then steeply, to 3.2. The accent curve, E prime over c, starts at 0, rises "
       "almost in a straight line at first and then steeply, to 3.0, staying below the upper curve. A dotted "
       "horizontal line marks 1. A vertical line at beta 0.6 meets the upper curve at 1.25 and the accent curve "
       "at 0.75.")


@figure("r1-11-boost", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def boost(c):
    f = ph.Frame(c, (0, 1), (0, 3.5), box=(0, 0, 3.0, 2.0))
    f.axes(r"\beta", r"\text{field}/B", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[0, 1, 2, 3], grid=False)
    c.path([f(0, 1.0), f(1, 1.0)], color="ink", width=style.GRID, dash="dotted")
    n = 300
    bs = [0.95 * i / n for i in range(n + 1)]
    f.curve((bs, [gam(x) for x in bs]), color="ink", width=style.VECTOR)
    f.curve((bs, [x * gam(x) for x in bs]), color="accent", width=style.CURVE)
    c.path([f(0.6, 0), f(0.6, 1.25)], color="ink", width=style.CONSTR, dash="dashed")
    f.point(0.6, 1.25)
    f.point(0.6, 0.75, color="accent")
    c.text(f(0.6, 1.25), "1.25", pos="above left", gap=3)
    c.text(f(0.6, 0.75), "0.75", pos="below right", gap=3, color="accent")
    c.label(f(0.88, gam(0.88)), "B'", pos="left", gap=4)
    c.label(f(0.93, 0.93 * gam(0.93)), "E'/c", pos="right", gap=4, color="accent")
