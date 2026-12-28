"""Q2, Chapter 6, fig:cmt-rates. A packet that swings, its mirror image, and four mean values in one period.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SHOTS = [("0", 1.0), (r"\tfrac18T", math.cos(math.pi / 4)), (r"\tfrac14T", 0.0)]
M = math.exp(-1)
assert f"{M:.2f} {(1 + M) / 2:.2f} {0.5 + 0.5:.1f}" == "0.37 0.68 1.0"
assert abs(sum(math.exp(-(x - 1) ** 2 / 2 - (x + 1) ** 2 / 2) * 0.01 for x in (-9 + i / 100 for i in range(1801)))
           / math.sqrt(math.pi) - M) < 1e-9
ALT = ("Panel a: three rows. In the first a filled hill stands at plus 1 and the line of its mirror image at minus 1. An "
       "eighth of a period later they are closer, and after a quarter they lie on top of each other. Panel b: the time from "
       "0 to one period. The mean place is a cosine from 1 to minus 1 and back. The mean momentum is a quarter period "
       "ahead of it: it first goes down to minus 1. The energy is a level line at 1.0, and the parity is a level line at 0.37.")


@figure("q2-06-rates", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def rates(a, b):
    g = ph.Frame(a, (-4, 4), (0, 3.2), box=(0, 0, 4.4, 3.8))
    g.axes("x/x_0", "", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[], over=(0.12, 0.0))
    xs = [-4 + i / 25 for i in range(201)]
    for i, (name, at) in enumerate(SHOTS):
        y = 2.2 - 1.05 * i
        a.region([g(-4, y)] + [g(x, y + 0.85 * math.exp(-(x - at) ** 2)) for x in xs] + [g(4, y)], color="accent", k=0.65,
                 edge=None)
        a.path([g(x, y + 0.85 * math.exp(-(x + at) ** 2)) for x in xs], color="ink", width=style.VECTOR)
        a.segment(g(-4, y), g(4, y), color="muted", width=style.CTRL)
        a.label(g(-4, y), name, pos="left", size="footnotesize")
    h = ph.Frame(b, (0, 1), (-1.2, 1.4), box=(0, 0, 4.4, 3.8))
    h.axes("t/T", "", "", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-1, 0, 1], over=(0.12, 0.1))
    h.curve(lambda t: math.cos(2 * math.pi * t), n=100, color="accent")
    h.curve(lambda t: -math.sin(2 * math.pi * t), n=100, color="accent", dash="dashed")
    b.segment(h(0, 1.0), h(1, 1.0), color="ink", width=style.CURVE)
    b.segment(h(0, M), h(1, M), color="ink", width=style.CURVE, dash="dashed")
    for t, y, s in ((0.5, 1.0, r"\langle E\rangle"), (0.5, M, r"\langle M\rangle")):
        b.label(h(t, y), s, pos="above", size="footnotesize", gap=3)
    b.label(h(0.41, -0.95), r"\langle x\rangle", pos="below left", size="footnotesize", gap=1)
    b.label(h(0.13, -0.8), r"\langle p\rangle", pos="below left", size="footnotesize", gap=1)
    a.caption, b.caption = "the packet and its image", "four mean values"
