"""F6, Chapter 3, fig:nlf-misra. The worked example: Misra1a fitted by LM from the first start of NIST.

(a) The 14 readings with the curve b1 (1 - exp(-b2 x)) at the start, b = (500, 0.0001) (dotted), after 3 steps,
b = (504.86, 0.000240) (dashed), and at the end, the certified b = (238.94, 0.000550) (solid). (b) The path of the
37 steps in the plane of b2 and b1, over the levels 0.3, 1, 3, 10, 30, 100 and 1000 of the sum of squares. The
first step overshoots to b1 = 674.17; the next two land in a long curved valley, where b1 b2 stays near 0.13. Along
that valley LM creeps for 30 steps with lambda = 0.01, down to b1 = 280.09 at step 30, and reaches the minimum in 7
more.
"""
import numpy as np

from _f6_03b import MC, MISRA, MX, MY, chi2, misra1a

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = [0.3, 1, 3, 10, 30, 100, 1000]
BOX = (1.0, 7.0, 150, 700)
assert len(MISRA) == 38


def rss(b2e4, b1):
    return chi2(misra1a, MX, MY, 1.0, [b1, b2e4 * 1e-4])


ALT = ("Two graphs. (a) Fourteen dots against x from 0 to 800 rise along a nearly straight line from 10 to 82. A "
       "solid curve passes through them. A dotted curve lies well below them, reaching 37 at the right, and a "
       "dashed curve lies close above the dots. (b) A map with b2 from 1 to 7 times 10^-4 across and b1 from 150 "
       "to 700 up: the level curves are long, thin and curved, falling from upper left to lower right. A path "
       "starts at a dot at b2 = 1, b1 = 500, jumps up and right to b1 = 674, drops into the valley near b2 = 2.4, "
       "b1 = 505, and runs down the valley in many short steps to a dot at b2 = 5.5, b1 = 239.")


@figure("f6-03-misra", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def misra(a, b):
    f = ph.Frame(a, (0, 800), (0, 100), box=(0, 0, 2.3, 1.7))
    f.axes("x", "y", "", "", xticks=[0, 200, 400, 600, 800], yticks=[0, 25, 50, 75, 100], grid=False, over=0.1)
    xs = np.linspace(0, 800, 200)
    f.curve((xs, misra1a(xs, MISRA[0])), color="ink", dash="dotted", width=style.VECTOR)
    f.curve((xs, misra1a(xs, MISRA[3])), color="ink", dash="dashed", width=style.VECTOR)
    f.curve((xs, misra1a(xs, MC["b"])), color="accent")
    for x, y in zip(MX, MY):
        f.point(x, y, r=1.4, color="ink")
    a.caption = "the readings"
    g = ph.Frame(b, BOX[:2], BOX[2:], box=(0, 0, 2.3, 1.7))
    g.axes("b_2", "b_1", "10^{-4}", "", xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[200, 300, 400, 500, 600, 700],
           grid=False, over=0.1)
    for lev in LEVELS:
        for pts in ph.contour(rss, BOX, lev, n=160):
            if len(pts) > 1:
                b.path(g.pts(pts[:, 0], pts[:, 1]), color="light", width=style.VECTOR)
    b.path(g.pts([p[1] * 1e4 for p in MISRA], [p[0] for p in MISRA]), color="accent", width=style.VECTOR)
    g.point(1.0, 500, r=1.8, color="accent")
    g.point(MC["b"][1] * 1e4, MC["b"][0], r=1.6, color="ink")
    b.caption = "the path of LM"
