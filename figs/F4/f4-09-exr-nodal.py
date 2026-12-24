"""F4, Chapter 9, fig:lgd-exr-nodal. The five real spherical harmonics of degree 4, in a mixed order, for exr:lgd-nodal.

Each sphere is S_4^m(cos theta) cos(m phi) drawn by harmonic() of _f4_09b from latitude 20 degrees and east longitude
15 degrees (45 degrees for m = 1, so that its nodal meridian is not on the rim): positive patches in a tint of
accent, negative ones grey, the nodal lines thin.
From left to right the orders are m = 2, 4, 0, 3, 1, labelled (a) to (e); the exercise asks the reader to find them.
The patches number l + 1 = 5 for m = 0 and 2m(l - m + 1) for m >= 1: 8, 12, 12 and 8 (asserted from the zeros).
"""

import math

import numpy as np
from _f4_09b import harmonic, nodes_theta

from phb.figlib import FULL, figure, style, tint

L = 4
ORDER = [2, 4, 0, 3, 1]
PATCHES = {m: (L + 1 if m == 0 else 2 * m * (len(nodes_theta(L, m)) + 1)) for m in ORDER}
assert PATCHES == {0: 5, 1: 8, 2: 12, 3: 12, 4: 8}
POS, NEG = tint("accent", 0.45), tint("ink", 0.7)
GAP = 2.5

ALT = ("Five spheres in a row, labelled a to e, seen from a little above the equator and shaded highlighted and grey "
       "by the sign of a pattern of degree 4. (a) Two circles of latitude and two great circles through the poles cut "
       "it into tiles. (b) Eight slices like the segments of an orange. (c) Five bands of latitude. (d) One circle of "
       "latitude, the equator, and three great circles through the poles. (e) Three circles of latitude and one "
       "great circle through the poles.")


def sphere(c, cx, l, m):
    patches, lines = harmonic(l, m)
    for sign, poly in patches:
        shade = POS if sign > 0 else NEG
        c.path([(cx + x, y) for x, y in poly], color=shade, width=style.CONSTR, closed=True, fill=shade, layer=1)
    for line in lines:
        c.path([(cx + x, y) for x, y in line], color="ink", width=style.CONSTR)
    t = np.linspace(0, 2 * math.pi, 181)
    c.path([(cx + math.cos(a), math.sin(a)) for a in t], color="ink", width=style.CTRL, closed=True)


@figure("f4-09-exr-nodal", size=(FULL, 1.35), alt=ALT)
def exr_nodal(c):
    for k, m in enumerate(ORDER):
        sphere(c, GAP * k, L, m)
        c.text((GAP * k, -1.15), f"({'abcde'[k]})", pos="below", size="small")
