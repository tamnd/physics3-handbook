"""E4, Chapter 2, fig:mpl-exr-spheroid. A prolate spheroid and the sphere that the stretch maps onto it.

A cut through the axis z, in fm, for the 175Lu numbers of exr:mpl-spheroid: half axes a = 7.69 fm along z and
b = 5.73 fm across, a/b = 1.342 (ink outline, light accent fill). The sphere of radius b (dashed) is the image of the
spheroid under z'' = (b/a) z, x'' = x; the stretch z = (a/b) z'' sends each point of the sphere straight up or down,
away from the plane z = 0, by the factor a/b: the arrows go from points of the circle at 25, 50, 130 and 155 degrees
from +z (and their mirror images below) to the points of the spheroid above them. Asserted: a and b of the text, and
that each arrow ends on the spheroid.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style, tint

AX, BX = 7.6929, 5.7313
assert round(AX, 2) == 7.69 and round(BX, 2) == 5.73 and round(AX / BX, 3) == 1.342
K = AX / BX


def ends(deg):
    t = math.radians(deg)
    x, z = BX * math.sin(t), BX * math.cos(t)
    return (x, z), (x, K * z)


for d in (25, 50, 130, 155):
    _, (x, z) = ends(d)
    assert abs((x / BX) ** 2 + (z / AX) ** 2 - 1) < 1e-12

ALT = ("An upright ellipse, taller than wide, lightly shaded, round a vertical axis z, and inside it a dashed circle "
       "that touches its sides. The half axes are marked a, up from the centre to the top of the ellipse, and b, "
       "across to its side. Short arrows go straight up from the upper half of the circle to the ellipse, and "
       "straight down from the lower half, showing the stretch along z.")


@figure("e4-02-exr-spheroid", size=(HALF, 2.6), alt=ALT)
def spheroid(c):
    t = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([BX * np.sin(t), AX * np.cos(t)], axis=1), color="ink", width=style.CURVE, closed=True,
           fill=tint("accent", 0.8))
    c.path(np.stack([BX * np.sin(t), BX * np.cos(t)], axis=1), color="muted", width=style.VECTOR, dash="dashed",
           closed=True)
    c.segment((0, -AX - 1.3), (0, AX + 1.6), color="muted", width=style.CONSTR, arrow="->")
    c.label((0, AX + 1.6), "z", pos="above", size="footnotesize")
    for d in (25, 50, 130, 155):
        for s in (1, -1):
            (x0, z0), (x1, z1) = ends(d)
            c.arrow((s * x0, z0), (s * x1, z1), color="accent", width=style.VECTOR)
    c.arrow((0, 0), (0, AX), color="ink", width=style.CTRL)
    c.label((0, AX * 0.75), "a", pos="right", size="footnotesize", halo=True)
    c.arrow((0, 0), (-BX, 0), color="ink", width=style.CTRL)
    c.label((-BX * 0.5, 0), "b", pos="above", size="footnotesize", halo=True)
    c.label((BX * 0.72, -AX * 0.95), "z = (a/b)\\,z''", pos="right", size="footnotesize")
