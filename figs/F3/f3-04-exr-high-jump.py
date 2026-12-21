"""F3, Chapter 4, fig:mul-exr-high-jump. A body of length 1.8 m bent over a bar into two arcs (exr:mul-high-jump).

Seen along the bar, so the bar is its round section (dark), just under the common top of the two arcs at height 0.
Solid: a half circle of length 1.8 m, radius 1.8/pi = 0.573 m, its centre 0.573 m below the top. Dashed: an arc of 120
degrees of the same length, radius 1.8/(2 pi/3) = 0.859 m, ending 60 degrees each side of the top. A wire arc of
radius R between -alpha and alpha has its centre of mass at R sin(alpha)/alpha from the centre of the circle (checked
by quadrature, asserted), so the centres of mass (accent dots) are 0.573 - 2(0.573)/pi = 0.208 m and 0.859 -
0.859 sin(60 degrees)/(pi/3) = 0.149 m below the top (asserted). Equal scales in metres; the two depths are marked.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 1.8                                          # m, the length of the body


def arc_cm(radius, alpha):
    """The distance of the centre of mass of the arc from the centre of its circle, by the trapezoid rule."""
    p = np.linspace(-alpha, alpha, 20001)
    return radius * float(np.trapezoid(np.cos(p), p)) / (2 * alpha)


ARCS = []
for alpha in (math.pi / 2, math.pi / 3):
    r = L / (2 * alpha)
    d = r - arc_cm(r, alpha)
    assert abs(d - (r - r * math.sin(alpha) / alpha)) < 1e-8
    ARCS.append((alpha, r, d))
(_, R1, D1), (_, R2, D2) = ARCS
assert round(R1, 3) == 0.573 and round(R1 - 2 * R1 / math.pi, 3) == 0.208 and round(D1, 3) == 0.208
assert round(R2, 3) == 0.859 and round(D2, 3) == 0.149
RB = 0.02                                        # the radius of the bar in the drawing (m)

ALT = ("A side view along a high-jump bar, which shows as a small dark circle. Two arcs of the same length, 1.8 "
       "metres, are bent over it with their tops at the same point just above the bar. The solid one is a half "
       "circle of radius 0.573 metres that hangs straight down on both sides. The dashed one is a flatter arc of 120 "
       "degrees, radius 0.859 metres, whose ends are higher and further out. On the vertical line through the top, "
       "an accent dot marks the centre of mass of each: 0.208 metres below the top for the half circle and 0.149 "
       "metres below the top for the flatter arc.")


@figure("f3-04-exr-high-jump", size=(4.1, 2.1), alt=ALT)
def high_jump(c):
    for (alpha, r, d), dash in zip(ARCS, ("solid", "dashed"), strict=True):
        t = np.linspace(math.pi / 2 - alpha, math.pi / 2 + alpha, 181)
        c.path(np.stack([r * np.cos(t), r * np.sin(t) - r], axis=1), color="ink", width=style.CURVE, dash=dash)
    c.circle((0, -RB), RB, color="ink", width=style.CONSTR, fill="ink")
    c.text((0, 0), "bar", pos="above", gap=3)
    c.construction((0, -2 * RB), (0, -R1 - 0.05))
    c.point((0, -D1), color="accent", r=2.2)
    c.point((0, -D2), color="accent", r=2.2)
    x1, x2 = -0.06, 0.06
    c.construction((0, -D1), (x1 - 0.02, -D1))
    c.construction((0, -D2), (x2 + 0.02, -D2))
    ph.dimension(c, (x1, 0), (x1, -D1), ext=False)
    ph.dimension(c, (x2, 0), (x2, -D2), ext=False)
    c.label((x1, -0.125), "0.208\\,\\mathrm{m}", pos="left", gap=2)
    c.label((x2, -0.125), "0.149\\,\\mathrm{m}", pos="right", gap=2)
    c.label((-R1, -R1), "R = 0.573\\,\\mathrm{m}", pos="below", gap=3)
    e = (R2 * math.cos(math.pi / 6), R2 * math.sin(math.pi / 6) - R2)
    c.label(e, "R = 0.859\\,\\mathrm{m}", pos="below", gap=3)
