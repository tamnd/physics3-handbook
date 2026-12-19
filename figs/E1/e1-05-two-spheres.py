"""E1, Chapter 5, fig:cap-two-spheres. Two spheres of radii R and 3R, joined by a thin wire (drawn short: in the
model they are far apart). They have one potential, so Q is in proportion to R and sigma and E at the surface to
1/R: the arrows of E at the small sphere are three times as long as those at the large one. Twelve plus signs are
drawn on each circle, so the signs are three times closer together on the small one, as sigma is."""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A small sphere of radius R on the left and a large sphere of radius 3R on the right, joined by a thin wire. "
       "Both carry plus signs, twelve each, so the signs are packed three times closer on the small sphere. Short "
       "arrows of the field point out of the large sphere; the arrows on the small sphere are three times as long.")

R1, R2 = 0.4, 1.2
C1, C2 = np.array([0.0, 0.0]), np.array([3.4, 0.0])


@figure("e1-05-two-spheres", size=(WIDE, 2.0), alt=ALT)
def two_spheres(c):
    c.view(-1.6, 5.0, -2.0, 1.6)
    ph.wire(c, [C1 + (R1, 0), C2 - (R2, 0)])
    for ctr, r, e, lab in ((C1, R1, 0.9, "E_1"), (C2, R2, 0.3, "E_2")):
        c.circle(ctr, r, color="ink", width=1.2, fill="white")
        for k in range(12):
            t = 2 * math.pi * (k + 0.5) / 12
            u = np.array([math.cos(t), math.sin(t)])
            c.label(ctr + (r - 0.11) * u, "+", pos="center", gap=0, color="accent", size="footnotesize", tick=True)
        for k, t in enumerate((math.pi / 2, math.pi * 0.85, math.pi * 1.25, -math.pi / 4)):
            u = np.array([math.cos(t), math.sin(t)])
            c.arrow(ctr + r * u, ctr + (r + e) * u, color="accent", width=1.2,
                    label=lab if k == 0 else None, pos="right")
    c.label(C1 - (0, R1 + 0.25), r"R,\ Q_1", pos="below")
    c.label(C2 - (0, R2 + 0.1), r"3R,\ Q_2 = 3Q_1", pos="below")
