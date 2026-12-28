"""M3, Chapter 5, fig:orb-ellipses. Two closed orbits of the same ellipse (semi-axes 1 and 0.8). (a) Under the pull
kappa/r^2 the centre of force is at a focus, so the near and far points are on opposite sides of it and the orbit
has one near point in each turn. (b) Under the spring force -k r the centre of force is the centre of the ellipse,
and the orbit has two near points in each turn."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

A, B = 1.0, 0.8
CF = math.sqrt(A * A - B * B)
T = np.linspace(0, 2 * math.pi, 241)
ELL = np.stack([A * np.cos(T), B * np.sin(T)], axis=1)
ALT = ("Two panels with the same ellipse. (a) A dot for the centre of force at a focus, right of the middle; the near "
       "point is the right end of the long axis and the far point the left end. (b) A dot for the centre of force at "
       "the middle; both ends of the short axis are near points and both ends of the long axis are far points.")


@figure("m3-05-ellipses", size=(FULL, 1.9), panels=2, alt=ALT)
def ellipses(a, b):
    for c in (a, b):
        c.path(ELL, color="ink", width=style.CURVE, closed=True)
        c.segment((-A, 0), (A, 0), color="muted", width=style.CONSTR, dash="dashed")
        c.segment((0, -B), (0, B), color="muted", width=style.CONSTR, dash="dashed")
    a.point((CF, 0), color="accent", r=3.0)
    a.text((CF, 0), "centre of force", pos="below left", gap=3, halo=True)
    a.point((A, 0), color="ink")
    a.point((-A, 0), color="ink")
    a.text((A, 0), "near", pos="right", gap=3)
    a.text((-A, 0), "far", pos="left", gap=3)
    a.caption = r"$U = -\kappa/r$"
    b.point((0, 0), color="accent", r=3.0)
    b.text((0, 0), "centre of force", pos="below", gap=4, halo=True)
    for s in (1, -1):
        b.point((0, s * B), color="ink")
        b.point((s * A, 0), color="ink")
    b.text((0, B), "near", pos="above", gap=3)
    b.text((0, -B), "near", pos="below", gap=3)
    b.text((A, 0), "far", pos="right", gap=3)
    b.text((-A, 0), "far", pos="left", gap=3)
    b.caption = r"$U = \tfrac12 kr^2$"
