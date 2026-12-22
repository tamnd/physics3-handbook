"""F3, Chapter 10, fig:mtx-near-parallel. Two nearly parallel lines: a small change of the data moves the crossing far.

(a) x + y = 2.00 and x + 1.01 y = 2.01 cross at (1, 1). With the right side 2.01 raised by 1 percent to 2.0301, the
second line (dashed) moves a little and the crossing goes to (-1.01, 3.01) (asserted). (b) y at the crossing against
the change p of that right side, in percent: y = 1 + 2.01 p, so a change of 1 percent gives 3.01, a change of 201
percent in y. The moving figure two-lines lets the reader tilt the second line.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = np.array([[1, 1], [1, 1.01]])


def crossing(p):
    """The answer when the right side 2.01 changes by p percent."""
    return np.linalg.solve(A, [2.0, 2.01 * (1 + p / 100)])


X0, X1 = crossing(0), crossing(1)
assert np.allclose(X0, (1, 1)) and np.allclose(X1, (-1.01, 3.01))
assert abs(np.linalg.cond(A) - 402) < 1

ALT = ("Two panels. (a) Two lines that fall from the upper left to the lower right, so close to parallel that "
       "they look like one wide line. They cross at the point 1, 1, an open dot. A third line, dashed, is the "
       "second line after a change of 1 percent in its right side. It crosses the first line far away, at a dot "
       "at minus 1.01, 3.01. (b) A graph of y at the crossing against the change in percent, from minus 1 to 1. "
       "It is a straight line through 1 at no change, rising to 3.01 at 1 percent.")


@figure("f3-10-near-parallel", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def near_parallel(a, b):
    a.axes(-2.4, 3.4, -0.9, 4.4, xticks=(-2, -1, 1, 2, 3), yticks=(1, 2, 3, 4), over=0.3)
    a.view(-2.7, 3.9, -1.2, 4.9)
    xs = (-2.6, 3.4)
    a.path([(x, 2 - x) for x in xs], color="ink", width=style.CURVE)
    a.path([(x, (2.01 - x) / 1.01) for x in xs], color="muted", width=style.CURVE)
    a.path([(x, (2.0301 - x) / 1.01) for x in xs], color="accent", width=style.CURVE, dash="dashed")
    a.point(X0, color="ink", hollow=True, r=2.6)
    a.point(X1, r"(-1.01,\,3.01)", pos="below left", color="accent", r=2.6)
    a.caption = "a change of 1 percent"

    f = ph.Frame(b, (-1, 1), (-1.5, 3.5), box=(0, 0, 2.6, 2.4))
    f.axes(r"p\;(\text{percent})", "y", "", "", xticks=(-1, -0.5, 0.5, 1), yticks=(-1, 0, 1, 2, 3), yat=0, xat=0)
    f.curve(lambda p: crossing(p)[1], -1, 1, color="accent", n=20)
    f.point(0, 1, color="ink", hollow=True, r=2.6)
    f.point(1, X1[1], "3.01", pos="left", color="accent", r=2.6)
    b.caption = "the crossing against the data"
