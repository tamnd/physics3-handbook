"""F3, Chapter 7, fig:lsi-elements. A path cut into elements, and the work of the force on each.

The path r(t) = (3t, t + 1.2 sin(pi t)), t from 0 to 1, runs from A = (0, 0) to B = (3, 1) in the field
F = (1, 0.6 - 0.5 x). (a) Eight elements Delta l_i (accent arrows along the path) and the force at the middle of each
(ink arrows). (b) The work of each element, F_i . Delta l_i (bars), and the running sum (dots, joined). The sum of the
eight is 3.98 and the integral by quadrature is 4.00 (asserted): the elements give the integral as they get shorter.
"""

import math

import numpy as np
from _f3_07 import line_integral

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

N = 8


def path(t):
    return np.array([3 * t, t + 1.2 * math.sin(math.pi * t)])


def dpath(t):
    return np.array([3.0, 1 + 1.2 * math.pi * math.cos(math.pi * t)])


def F(x, y):
    return np.array([1.0, 0.6 - 0.5 * x])


PTS = np.array([path(t) for t in np.linspace(0, 1, N + 1)])
MID = np.array([path((k + 0.5) / N) for k in range(N)])
DW = np.array([float(np.dot(F(*m), q - p)) for m, p, q in zip(MID, PTS[:-1], PTS[1:])])
EXACT = line_integral(F, path, dpath)
assert round(DW.sum(), 2) == 3.98 and round(EXACT, 2) == 4.00
assert (DW > 0).all()

ALT = ("(a) A curved path from A at the lower left, rising in an arch to B at the right, cut into eight short "
       "pieces drawn as arrows along it. At the middle of each piece an arrow shows the force there: the forces "
       "point to the right and tilt from up at the left to down at the right. (b) A bar for each of the eight "
       "pieces, the work of the force on that piece, the force dotted with the piece. The bars are all above zero, "
       "and the dots above them give the running sum, which grows to about 4 at the last piece.")


@figure("f3-07-elements", size=(FULL, 2.3), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def elements(a, b):
    a.view(-0.3, 3.4, -0.4, 2.3)
    fine = np.array([path(t) for t in np.linspace(0, 1, 121)])
    a.path(fine, color="muted", width=style.CONSTR)
    for p, q in zip(PTS[:-1], PTS[1:]):
        a.path([p, q], color="accent", width=style.CURVE, arrow="->")
    for m in MID:
        ph.force(a, m, 0.38 * F(*m), color="ink", width=style.VECTOR)
    a.point(PTS[0], "A", pos="below")
    a.point(PTS[-1], "B", pos="below")
    a.label((PTS[2] + PTS[3]) / 2, r"\Delta\boldsymbol{\ell}_i", pos="above left", color="accent", gap=4)
    a.label(MID[5] + 0.38 * F(*MID[5]), r"\mathbf{F}_i", pos="right", gap=2)
    a.caption = "elements of the path"

    f = ph.Frame(b, (0, N + 0.5), (0, 4.4), box=(0, 0, 2.6, 2.0))
    f.axes("i", "", xticks=range(1, N + 1), yticks=[0, 1, 2, 3, 4])
    run = np.cumsum(DW)
    for k, w in enumerate(DW, start=1):
        x0, x1 = k - 0.3, k + 0.3
        b.path([f(x0, 0), f(x1, 0), f(x1, w), f(x0, w)], color="accent", width=style.CTRL, closed=True,
               fill=tint("accent", 0.75))
    b.path([f(k, r) for k, r in enumerate(run, start=1)], color="ink", width=style.VECTOR)
    for k, r in enumerate(run, start=1):
        b.point(f(k, r), color="ink", r=1.4)
    b.label(f(N, run[-1]), r"\sum \mathbf{F}_i\cdot\Delta\boldsymbol{\ell}_i", pos="left", size="footnotesize",
            gap=5)
    b.label(f(4.5, 0.45), r"\mathbf{F}_i\cdot\Delta\boldsymbol{\ell}_i", pos="above", size="footnotesize", gap=4)
    b.caption = "the work of each element"
