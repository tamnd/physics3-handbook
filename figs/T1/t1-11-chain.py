"""T1, Chapter 11, fig:mxr-chain. A toy chain of 20 links and the number of its shapes.

Each link has the length b and points to the right or the left. The links go down the page one under the other, a
little apart, so that each one shows; only the steps along the chain count. (a) A coiled shape with 10 links each
way, whose ends meet. (b) A stretched shape with 16 links to the right and 4 to the left, whose ends lie 12 b apart.
(c) The number of shapes Omega = C(20, n) with n links to the right, on a scale of powers of ten, from
chain_omega() of _t1_11. Asserted: the two shapes, Omega(10) = 184756, Omega(16) = 4845 and Omega(20) = 1.
"""

import math

from _t1_11 import chain_omega

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 20
COILED = "RRLRLLLRRLRRLLRLRLLR"
STRETCHED = "RRRLRRRRRLRRRRLRRRLR"
assert len(COILED) == len(STRETCHED) == N
assert COILED.count("R") == 10 and STRETCHED.count("R") == 16
assert chain_omega(N, 10) == 184756 and chain_omega(N, 16) == 4845 and chain_omega(N, 20) == 1
DY = 0.3                     # the gap between one link and the next, in links


def chain(c, links, x0=0.0):
    """Draw the links from (x0, 0) downwards; give back the two ends."""
    x, y = x0, 0.0
    for i, s in enumerate(links):
        step = 1.0 if s == "R" else -1.0
        if i:
            c.path([(x, y + DY), (x, y)], color="muted", width=style.CONSTR, dash="dotted")
        c.arrow((x, y), (x + step, y), color="series5" if s == "R" else "series1", width=style.VECTOR)
        x += step
        y -= DY
    c.point((x0, 0.0), r=1.7)
    c.point((x, y + DY), r=1.7)
    return x, y + DY


ALT = ("Three panels. (a) A chain of 20 short arrows going down the page one under the other, each pointing to "
       "the right or the left, 10 each way. It wanders back and forth, and its last arrow ends right under the "
       "start of the first. (b) A chain of 20 arrows, 16 pointing to the right and 4 to the left. It drifts to "
       "the right, and its end lies 12 links to the right of its start. (c) A graph of the number of shapes, on "
       "a scale of powers of ten from 1 to a million, against the number of links to the right, from 10 to 20. "
       "The dots fall from 184756 at 10, slowly at first and then faster, to 20 at 19 and 1 at 20.")


@figure("t1-11-chain", size=(FULL, 2.1), panels=3, ratios=(4.2, 13.5, 10.5), alt=ALT)
def toy_chain(a, b, c):
    x, y = chain(a, COILED)
    assert abs(x) < 1e-9
    a.path([(0, y - 0.5), (0, 0.4)], color="muted", width=style.CONSTR, dash="dashed")
    a.caption = "coiled"
    x, y = chain(b, STRETCHED)
    assert abs(x - 12) < 1e-9
    ph.dimension(b, (0, y - 0.6), (x, y - 0.6), r"12\,b")
    b.caption = "stretched"
    f = ph.Frame(c, (10, 20), (0, 6), box=(0, y - 0.6, 8.0, 0.0))
    f.axes("n", r"\Omega", "", "", xticks=[10, 12, 14, 16, 18, 20], yticks=range(7),
           yticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5", "10^6"], grid=True, over=0.4)
    for n in range(10, N + 1):
        f.point(n, math.log10(chain_omega(N, n)), color="series5", r=1.9)
    c.label(f(10.6, 5.72), "184756", pos="right", color="series5", gap=0)
    f.point(20, 0.0, "1", pos="above", color="series5", r=1.9)
    c.caption = "shapes"
