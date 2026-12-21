"""F3, Chapter 7, fig:lsi-river. The flow of a river through a flat cross-section, cut into patches.

A model channel of the width w = 10 m and the depth d = 2.0 m, seen along the flow. The speed of the water through the
cross-section is v = v0 (1 - (2y/w)^2) sqrt(z/d), with v0 = 1.5 m/s at the middle of the surface, y across from the
middle and z up from the bed: zero at the banks and the bed. The grey bands are the speed every 0.25 m/s (darker is
faster), and the grid cuts the section into 10 x 4 patches of 1.0 m x 0.5 m. The sum of v Delta A at the middles of the
patches is 13.53 m^3/s; the integral is (4/9) v0 w d = 13.33 m^3/s (asserted).
"""

import math

import numpy as np
from _f3_05 import sample, shade

from phb.figlib import FULL, figure, style

V0, W, D = 1.5, 10.0, 2.0
NY, NZ = 10, 4


def v(y, z):
    return V0 * (1 - (2 * y / W) ** 2) * math.sqrt(max(z, 0.0) / D)


DY, DZ = W / NY, D / NZ
MIDSUM = sum(v(-W / 2 + (i + 0.5) * DY, (j + 0.5) * DZ) * DY * DZ for i in range(NY) for j in range(NZ))
assert round(MIDSUM, 2) == 13.53 and round(4 / 9 * V0 * W * D, 2) == 13.33
GRID = sample(v, (-W / 2, W / 2, 0.0, D), n=120)
LEVELS = [0.25, 0.5, 0.75, 1.0, 1.25]

ALT = ("A cross-section of a river seen along the flow, a rectangle 10 metres wide and 2 metres deep, shaded in grey: "
       "light near the bed and the banks, where the water is slow, and dark near the middle of the surface, where it "
       "is fastest. Thin lines join points of equal speed. A grid cuts the rectangle into 10 by 4 patches, and one "
       "patch is marked delta A.")


@figure("f3-07-river", size=(FULL, 1.75), alt=ALT)
def river(c):
    c.view(-5.9, 6.6, -0.45, 2.5)
    shade(c, GRID, LEVELS, light=0.97, dark=0.55, width=style.CONSTR)
    for i in range(NY + 1):
        x = -W / 2 + i * DY
        c.path([(x, 0), (x, D)], color="ink", width=style.CONSTR)
    for j in range(NZ + 1):
        c.path([(-W / 2, j * DZ), (W / 2, j * DZ)], color="ink", width=style.CONSTR)
    c.path([(-W / 2, D), (-W / 2, 0), (W / 2, 0), (W / 2, D)], color="ink", width=style.CURVE)
    c.path([(-W / 2 - 0.4, D), (W / 2 + 0.4, D)], color="accent", width=style.VECTOR)
    c.path([(3.0, 0.5), (4.0, 0.5), (4.0, 1.0), (3.0, 1.0)], color="accent", width=style.CURVE, closed=True)
    c.label((3.5, 0.75), r"\Delta A", pos="center", color="accent", size="footnotesize", halo=True)
    c.text((5.4, D), "surface", pos="right", size="footnotesize", color="accent")
    c.label((0.0, 0.0), r"w = 10\,\mathrm{m}", pos="below", gap=3, size="footnotesize")
    c.label((W / 2, D / 2), r"d = 2.0\,\mathrm{m}", pos="right", gap=3, size="footnotesize")
