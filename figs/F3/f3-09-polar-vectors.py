"""F3, Chapter 9, fig:crv-polar-vectors. The polar unit vectors at four points of the plane.

The points (r, phi) = (1.1, 30), (2.2, 30), (1.5, 150) and (1.4, 280) degrees, each with r-hat (accent) and phi-hat
(ink) of length 0.6 from eq:crv-polar-unit, at right angles (asserted). The dashed ray at 30 degrees passes through
the first two points, whose pairs are the same vectors.
"""

import numpy as np
from _f3_09 import phat, polar, rhat

from phb.figlib import WIDE, figure, style

PTS = ((1.1, 30.0), (2.2, 30.0), (1.5, 150.0), (1.4, 280.0))
U = 0.6
for _, p in PTS:
    assert abs(rhat(p) @ phat(p)) < 1e-12

ALT = ("Axes x and y with the origin O. At four points of the plane two short arrows start at right angles to each "
       "other: r hat points straight away from the origin, and phi hat points a quarter turn counterclockwise from "
       "it, along the circle round the origin. Two of the points lie on one dashed ray from the origin, at different "
       "distances, and their two pairs of arrows are the same. At the points in other directions the pairs are "
       "turned.")


@figure("f3-09-polar-vectors", size=(WIDE, 3.1), alt=ALT)
def polar_vectors(c):
    c.view(-2.1, 3.15, -2.05, 1.95)
    c.arrow((-2.0, 0), (3.1, 0), color="muted", width=style.AXIS)
    c.arrow((0, -2.0), (0, 1.9), color="muted", width=style.AXIS)
    c.label((3.1, 0), "x", pos="below", gap=2)
    c.label((0, 1.9), "y", pos="left", gap=2)
    c.label((0, 0), "O", pos="below left", math=False, gap=2)
    c.segment((0, 0), polar(3.0, 30.0), color="muted", width=style.CONSTR, dash="dashed")
    for i, (r, p) in enumerate(PTS):
        a = polar(r, p)
        c.right_angle(a, a + rhat(p), a + phat(p), s=4.5, color="muted")
        c.arrow(a, a + U * rhat(p), color="accent", width=style.CURVE)
        c.arrow(a, a + U * phat(p), color="ink", width=style.VECTOR)
        c.point(a, r=1.5)
        if i in (1, 2):
            c.label(a + U * rhat(p), "\\hat{\\mathbf{r}}", pos="right" if i == 1 else "above", color="accent", gap=2)
            c.label(a + U * phat(p), "\\hat{\\boldsymbol{\\varphi}}", pos="above" if i == 1 else "left", gap=2)
    c.label(polar(0.55, 15.0), "30^\\circ", pos="center")
    c.arc((0, 0), 0.4, 0.0, 30.0, color="muted", width=style.CONSTR)
