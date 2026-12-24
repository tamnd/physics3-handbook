"""F4, Chapter 9, fig:lgd-harmonics. The real spherical harmonics S_l^m(cos theta) cos(m phi) for l = 0 to 3.

One row for each l, from l = 0 at the top, and m = 0 to l from left to right; each sphere is drawn by harmonic() of
_f4_09b in the orthographic view from latitude 20 degrees and east longitude 15 degrees (45 degrees for m = 1, so that
its nodal meridian is not on the rim):
positive patches in a tint of accent, negative ones grey, the nodal lines thin. Each has l nodal lines in all, l - m
circles of latitude and m great circles through the poles (asserted from the zeros). The row labels l = 0 to 3 stand
at the left and the column labels m = 0 to 3 above the top sphere of each column.
"""

import math

import numpy as np
from _f4_09b import harmonic, nodes_theta

from phb.figlib import WIDE, figure, style, tint

for l in range(4):
    for m in range(l + 1):
        assert len(nodes_theta(l, m)) + m == l
POS, NEG = tint("accent", 0.45), tint("ink", 0.7)
GAP = 2.5

ALT = ("Ten small spheres in four rows, seen from a little above the equator, shaded highlighted and grey by the sign "
       "of a pattern. Row l = 0 holds one sphere of one shade. Each lower row has one more sphere, for m = 0 up to l. "
       "In the first column the patterns are bands of latitude, one more band in each row; in the last sphere of "
       "each row the patterns are slices like the segments of an orange, 2, 4 and 6 of them; between, the "
       "spheres are cut both by circles of latitude and by great circles through the poles.")


def sphere(c, cx, cy, l, m):
    patches, lines = harmonic(l, m)
    for sign, poly in patches:
        shade = POS if sign > 0 else NEG
        c.path([(cx + x, cy + y) for x, y in poly], color=shade, width=style.CONSTR, closed=True, fill=shade, layer=1)
    for line in lines:
        c.path([(cx + x, cy + y) for x, y in line], color="ink", width=style.CONSTR)
    t = np.linspace(0, 2 * math.pi, 181)
    c.path([(cx + math.cos(a), cy + math.sin(a)) for a in t], color="ink", width=style.CTRL, closed=True)


@figure("f4-09-harmonics", size=(WIDE, 3.6), alt=ALT)
def harmonics(c):
    for l in range(4):
        c.label((-1.4, -GAP * l), f"\\ell = {l}", pos="left", size="small")
        for m in range(l + 1):
            sphere(c, GAP * m, -GAP * l, l, m)
    for m in range(4):
        c.label((GAP * m, -GAP * m + 1.25), f"m = {m}", pos="above", size="small")
