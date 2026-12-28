"""Q2, Chapter 6, fig:cmt-square. A stretch S = diag(2, 1) and a quarter turn R act on a square in both orders.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import act, comm, mul  # noqa: E402

S, R, ONE = [[2, 0], [0, 1]], [[0, -1], [1, 0]], [[1, 0], [0, 1]]
assert mul(R, S) == [[0, -1], [2, 0]] and mul(S, R) == [[0, -2], [1, 0]] and comm(S, R) == [[0, -1], [-1, 0]]
ALT = ("Picture a: a square with a red corner at the upper right becomes a wide box, and then a tall box with the red corner "
       "at the upper left. Picture b: the square is turned first, with the red corner at the upper left, and then it "
       "becomes a wide box with the red corner at the upper left.")


def shape(c, m, x):
    p = [act(m, q) for q in ((0.45, 0.45), (-0.45, 0.45), (-0.45, -0.45), (0.45, -0.45))]
    c.region([(x + u, v) for u, v in p], color="muted", k=0.82, edge="ink")
    f = [act(m, q) for q in ((0.45, 0.45), (0.17, 0.45), (0.45, 0.17))]
    c.region([(x + u, v) for u, v in f], color="accent", k=0.0, edge="accent")


def way(c, first, second, xs, names):
    for x, m in zip(xs, (ONE, first, mul(second, first))):
        shape(c, m, x)
    for x, n in zip(((xs[0] + xs[1]) / 2, (xs[1] + xs[2]) / 2), names):
        x += (0.23 if first is S else 0.0) * (-1 if n == "S" else 1) if first is S else (-0.23 if n == "S" else 0)
        c.arrow((x - 0.3, 0), (x + 0.3, 0), color="ink", width=style.VECTOR)
        c.label((x, 0), rf"\hat{{{n}}}", pos="above", size="footnotesize", gap=4)
    c.view(-0.7, 6.3, -1.05, 1.05)


@figure("q2-06-square", size=(FULL, 1.6), panels=2, share=True, alt=ALT)
def moves(a, b):
    way(a, S, R, (0, 2.75, 5.5), "SR")
    way(b, R, S, (0, 2.2, 5.0), "RS")
    a.caption, b.caption = "a tall box", "a wide box"
