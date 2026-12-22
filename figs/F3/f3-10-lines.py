"""F3, Chapter 10, fig:mtx-lines. The three cases of two equations in two unknowns.

(a) x + y = 3 and x - y = 1 cross at (2, 1). (b) x + y = 2 and x + y = 3 are parallel: subtracting gives 0 = 1.
(c) x + y = 2 and 2x + 2y = 4 are the same line: elimination gives 0 = 0. The determinants are -2, 0 and 0
(asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style

CASES = [((1, 1, 3), (1, -1, 1)), ((1, 1, 2), (1, 1, 3)), ((1, 1, 2), (2, 2, 4))]
DETS = [np.linalg.det(np.array([r1[:2], r2[:2]], float)) for r1, r2 in CASES]
assert np.allclose(DETS, (-2, 0, 0))
assert np.allclose(np.linalg.solve([[1, 1], [1, -1]], [3, 1]), (2, 1))

ALT = ("Three small graphs, each with the axes x and y from 0 to 3. (a) Two lines cross: one falls and one rises, "
       "and they meet at a dot at the point 2, 1, marked one answer. (b) Two parallel falling lines that never "
       "meet, marked 0 equals 1. (c) Two equations that give the same falling line, drawn one on the other, "
       "marked 0 equals 0.")


def line(c, a, b, d, **kw):
    """The line a x + b y = d across the box 0 to 3.5."""
    if abs(b) > 1e-12:
        c.path([(x, (d - a * x) / b) for x in (-0.3, 3.7)], **kw)
    else:
        c.path([(d / a, -0.3), (d / a, 3.7)], **kw)


def frame(c, caption):
    c.axes(0, 3.4, 0, 3.4, xticks=(1, 2, 3), yticks=(1, 2, 3), over=0.3)
    c.view(-0.4, 3.9, -0.4, 3.9)
    c.caption = caption


@figure("f3-10-lines", size=(FULL, 1.8), panels=3, alt=ALT)
def lines(a, b, c):
    (r1, r2), (s1, s2), (t1, t2) = CASES
    frame(a, "one answer")
    line(a, *r1, color="ink", width=style.CURVE)
    line(a, *r2, color="muted", width=style.CURVE)
    a.point((2, 1), color="accent", r=2.6)
    frame(b, "no answer")
    line(b, *s1, color="ink", width=style.CURVE)
    line(b, *s2, color="muted", width=style.CURVE)
    b.label((2.4, 2.4), "0 = 1", pos="center")
    frame(c, "a line of answers")
    line(c, *t1, color="accent", width=style.CURVE + 1.2)
    line(c, *t2, color="ink", width=style.VECTOR, dash="dashed")
    c.label((2.4, 2.4), "0 = 0", pos="center")
