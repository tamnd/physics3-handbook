"""Q2, Chapter 2, fig:sst-ex-half-box. A wave function spread evenly over the left half of a box, and the sum of its
first eight terms, c_n = 2 (1 - cos(n pi/2))/(n pi) (exr:sst-half-box, asserted).
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

AMP = [2 * (1 - math.cos(n * math.pi / 2)) / (n * math.pi) for n in range(1, 9)]
assert [f"{c * c:.3f}" for c in AMP[:4]] == ["0.405", "0.405", "0.045", "0.000"]
assert f"{sum(c * c for c in AMP):.3f}" == "0.925"
ALT = ("A box from 0 to a. The dashed start is a rectangle of the height square root of 2 over a from 0 to a half, "
       "and zero in the right half. The solid sum of eight terms rises steeply at the left wall, ripples about the "
       "top of the rectangle, falls steeply through its edge in the middle and ripples about zero on the right.")


@figure("q2-02-ex-half-box", size=(WIDE, 2.2), alt=ALT)
def ex_half_box(c):
    g = ph.Frame(c, (0, 1), (-0.4, 1.9), box=(0, 0, 7.8, 3.5))
    g.axes("x", r"\Psi", "", "", xticks=[], yticks=[], over=(0.25, 0.1), xat=0)
    c.segment(g(1, -0.4), g(1, 1.9), color="ink", width=style.VECTOR)
    top = math.sqrt(2)
    c.path([g(0, 0), g(0, top), g(0.5, top), g(0.5, 0), g(1, 0)], color="ink", dash="dashed", width=style.VECTOR)
    g.curve(lambda x: sum(p * box(n, x) for n, p in enumerate(AMP, 1)), n=400, color="accent")
    c.label(g(0, top), r"\sqrt{2/a}", pos="left", size="footnotesize", gap=4)
    for x, name in ((0, "0"), (0.5, "a/2"), (1, "a")):
        c.label(g(x, -0.4), name, pos="below", size="footnotesize")
