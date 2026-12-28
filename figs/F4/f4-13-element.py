"""F4, Chapter 13, fig:var-element. A track described by its depth y(x), and one short piece of it.

The track is y = 1.5 x - 0.5 x^2 (the member a = 0.5 of the family of section 1) from x = 0 to X = 2, drawn with the
depth downward and the x axis along the level of the start. The bead is drawn at x = 0.35, at the depth 0.464,
with its velocity along the tangent (slope 1.15). The piece ds runs from x = 0.9 to 1.35 (depths 0.945 and 1.114):
the legs dx = 0.45 and dy = 0.169 of its small triangle, with the curve between them in accent.
"""

import math

import numpy as np

from phb.figlib import figure, style

X = 2.0
XB, X0, X1 = 0.35, 0.9, 1.35

ALT = ("Axes with x to the right along the level of the start and y pointing down. A track runs from the start at "
       "the origin down to a low point and up a little to its end at X. A bead on the track at the depth y, marked "
       "by a dashed line from the x axis, has its velocity v along the track. Further on, a short piece ds of the "
       "track is highlighted, with the small horizontal step dx and the vertical step dy that it spans.")


def y(x):
    return 1.5 * x - 0.5 * x * x


assert round(y(XB), 3) == 0.464 and round(y(X0), 3) == 0.945 and round(y(X1), 3) == 1.114 and y(X) == 1.0


def P(x):
    return np.array([x, -y(x)])


@figure("f4-13-element", size=(3.6, 2.1), alt=ALT)
def element(c):
    c.path([(0, 0), (X + 0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((X + 0.3, 0), "x", pos="right", gap=3)
    c.path([(0, 0), (0, -1.35)], color="ink", width=style.AXIS, arrow="->")
    c.label((0, -1.35), "y", pos="below", gap=3)
    c.tick((X, 0), (0, 1))
    c.label((X, 0), "X", pos="above", gap=3)
    c.path([(X, 0), (X, -1.0)], color="muted", width=style.CONSTR, dash="dashed")
    xs = np.linspace(0, X, 200)
    c.path(np.stack([xs, -y(xs)], axis=1), color="ink", width=style.CURVE)
    p = P(XB)
    c.path([(XB, 0), p], color="muted", width=style.CONSTR, dash="dashed")
    c.label((XB, -0.5 * y(XB)), "y", pos="left", gap=3)
    s = 1.5 - XB
    u = np.array([1.0, -s]) / math.hypot(1.0, s)
    c.arrow(p, p + 0.42 * u, color="ink", width=style.VECTOR)
    c.label(p + 0.42 * u, "v", pos="below left", gap=2)
    c.point(p, r=2.4)
    a, b = P(X0), P(X1)
    k = np.array([X1, a[1]])
    c.path([a, k, b], color="muted", width=style.CONSTR)
    seg = np.linspace(X0, X1, 40)
    c.path(np.stack([seg, -y(seg)], axis=1), color="accent", width=1.8)
    c.label((0.5 * (X0 + X1), a[1]), "\\mathrm{d}x", pos="above", gap=2)
    c.label((X1, 0.5 * (a[1] + b[1])), "\\mathrm{d}y", pos="right", gap=2)
    c.label(P(0.5 * (X0 + X1)), "\\mathrm{d}s", pos="below left", color="accent", gap=3)
