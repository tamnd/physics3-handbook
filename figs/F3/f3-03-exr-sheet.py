"""F3, Chapter 3, fig:itg-exr-sheet. A large charged sheet seen edge on, cut into strips (exr:itg-sheet).

The sheet lies along the x axis, seen edge on; the strips run into the page. The point P is at the distance d = 1
above the origin, and the strip at x = 1.3 d gives a field along the line from it to P, whose part at a right angle
to the sheet is the size times d/sqrt(x^2 + d^2) = 0.61 (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

X, D = 1.3, 1.0
assert abs(D / math.hypot(X, D) - 0.61) < 0.005

ALT = ("A long horizontal sheet seen edge on, divided by short marks into thin strips. A point P sits at the distance "
       "d above the sheet. One strip at the distance x to the right of the foot of P is shaded and labelled sigma d "
       "x. A thin line joins it to P, and at P an arrow d E points away from the strip, up and to the left. A dashed "
       "arrow from P straight up shows the part of d E at a right angle to the sheet.")


@figure("f3-03-exr-sheet", size=(WIDE, 2.0), alt=ALT)
def sheet(c):
    c.segment((-2.4, 0), (2.4, 0), width=2.4, color="muted")
    for x in np.arange(-2.4, 2.41, 0.2):
        c.segment((x, -0.07), (x, 0.07), color="ink", width=style.CONSTR)
    P = np.array([0.0, D])
    c.point(P, "P", pos="right")
    c.segment((0, 0), P, color="muted", width=style.CTRL, dash="dashed")
    c.label((0, D / 2), "d", pos="left")
    e = np.array([X, 0.0])
    c.polygon([e + (-0.1, -0.07), e + (0.1, -0.07), e + (0.1, 0.07), e + (-0.1, 0.07)], fill="accent", color="accent")
    c.label(e + (0.1, 0.05), "\\sigma\\,\\mathrm{d}x", pos="above right")
    c.label(e + (0, -0.1), "x", pos="below")
    c.label((0, -0.1), "0", pos="below")
    c.segment(e, P, color="muted", width=style.CONSTR)
    u = (P - e) / np.linalg.norm(P - e)
    tip = P + 0.9 * u
    c.arrow(P, tip, color="accent", width=style.VECTOR, label="\\mathrm{d}\\mathbf{E}", pos="above left")
    c.arrow(P, (P[0], tip[1]), color="ink", width=style.CTRL, dash="dashed")
