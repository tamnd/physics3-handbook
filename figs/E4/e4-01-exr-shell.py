"""E4, Chapter 1, fig:bnd-exr-shell. A charge inside a grounded hollow sphere (exr:bnd-inside-sphere).

Units with the radius a = 1 and q/(4 pi eps0) = 1. The charge q = 1 sits at d = 0.5 on the x axis, and its image
-q a/d = -2 at a^2/d = 2, outside the sphere (eq:bnd-sphere-image read from inside). Asserted: the potential is zero
on the sphere at 12 points, to 1e-12. Equipotentials 0.25, 0.5, 1, 2 and 4 inside the sphere, the image as an open
circle with the dashed line from the centre, and the force on q toward the near wall (accent arrow).
"""

import math

import numpy as np

from _e4_01 import keep, pot
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

D = 0.5
CH = [(1.0, D, 0.0), (-1 / D, 1 / D, 0.0)]
for t in np.linspace(0, math.pi, 12):
    assert abs(pot(CH, math.cos(t), math.sin(t))) < 1e-12

BOX = (-1.25, 2.45, -1.25, 1.25)


def inside(x, y):
    return x * x + y * y < 1.0


ALT = ("A circle, the grounded sphere, with a charge q inside it, halfway from the centre to the right wall. "
       "Closed equipotentials ring the charge; the outer ones are pushed out of round toward the left, where there "
       "is more room. Outside the circle on the right, at twice the radius, an open circle marks the image minus 2q, "
       "joined to the centre by a dashed line. A short arrow on the charge points right, toward the near wall.")


@figure("e4-01-exr-shell", size=(FULL * 0.55, 1.9), alt=ALT)
def shell(c):
    c.view(*BOX)
    c.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.9))
    for lev in (0.25, 0.5, 1.0, 2.0, 4.0):
        for p in keep(ph.contour(lambda x, y: pot(CH, x, y), (-1.0, 1.0, -1.0, 1.0), lev, n=240), inside):
            c.path(p, color="ink", width=style.VECTOR)
    c.segment((0, 0), (1 / D, 0), color="muted", width=style.GRID, dash="dashed")
    c.point((0, 0), color="ink", r=0.03)
    ph.charge(c, (D, 0.0), 1, r=0.09)
    c.label((D - 0.06, 0.06), "q", pos="above left", color="accent")
    c.arrow((D + 0.1, 0.0), (D + 0.42, 0.0), color="accent", width=style.CURVE)
    c.label((1.04, -0.04), "F", pos="below right", color="accent")
    c.point((1 / D, 0.0), "-2q", pos="above", hollow=True, color="muted")
