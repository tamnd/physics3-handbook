"""E1, Chapter 10, fig:far-flux-def. The flux through a flat surface in a uniform field.

A flat surface of area A lies level and is seen from a little above, so it shows as a parallelogram; its unit normal
n points straight up from its centre. The field B is uniform: parallel arrows of equal length, at theta = 40 deg to
the normal. One B arrow goes through the centre, and the angle theta is marked between it and the normal. Not to
scale.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

THETA = 40.0                                      # deg, the angle between n and B
N = np.array([0.0, 1.0])                          # the normal, up the page
D = np.array([math.sin(math.radians(THETA)), math.cos(math.radians(THETA))])     # the direction of B
SURF = [(-1.4, -0.45), (1.3, -0.45), (1.7, 0.45), (-1.0, 0.45)]
THROUGH = [(-0.85, 0.05), (0.0, 0.0), (0.6, -0.1), (1.2, -0.3)]                  # where the B arrows cross
BACK, FRONT = 0.75, 0.85                          # the length of a B arrow below and above the surface
assert abs(math.degrees(math.acos(N @ D)) - THETA) < 1e-9
# the B arrows on the left of the normal pass above its tip, so they do not cross it
assert all(x >= 0 or y + FRONT * D[1] < y - x * D[1] / D[0] for x, y in THROUGH)
GAPS = np.diff([x * D[1] - y * D[0] for x, y in THROUGH])        # the spacing of the arrows across B
assert GAPS.min() > 0.5

ALT = ("A flat surface of area A seen from a little above, with its unit normal n pointing up from its centre. "
       "Four parallel B arrows cross the surface, tilted at the angle theta, 40 degrees, from the normal. The angle "
       "theta is marked between n and the B arrow through the centre.")


@figure("e1-10-flux-def", size=(WIDE, 2.4), alt=ALT)
def flux_def(c):
    c.region(SURF, color="muted", k=0.8, edge="ink", width=style.CURVE)
    c.label((0.62, 0.3), "A", pos="center")
    for i, p in enumerate(THROUGH):
        p = np.array(p)
        c.arrow(p - BACK * D, p + FRONT * D, color="accent", width=style.VECTOR,
                label=r"\mathbf{B}" if i == len(THROUGH) - 1 else None, pos="right")
    o = np.zeros(2)
    c.arrow(o, 0.95 * N, color="ink", width=style.VECTOR, label=r"\hat{\mathbf{n}}", pos="above")
    c.angle(o, D, N, label=r"\theta", r=22)
