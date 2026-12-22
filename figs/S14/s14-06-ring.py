"""S14, Chapter 6, fig:inr-ring. Forces add as vectors. (a) Three spring scales pull a small ring on a table, seen
from above, at equal angles (RING_DIRS of _s14_06a), each reading RING_F = 2.0 N; the ring stays at rest. (b) The
three pulls drawn head to tail close a triangle, so their vector sum is zero. Both panels on one scale: the arrows of
(b) are 0.65 units for each newton.
"""

import math

import numpy as np
from _s14_06a import RING_DIRS, RING_F, spring_scale

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.65            # units for each newton in (b)
L = 1.45            # the length from the ring to the hand end of a scale in (a)
R = 0.07            # the ring

ALT = ("Two panels. (a) A small ring seen from above, with three spring scales tied to it. The scales point up, down "
       "to the left and down to the right, at equal angles, and each one reads 2.0 N. (b) Three arrows of 2.0 N, in "
       "the same three directions, drawn head to tail. They close a triangle: the last arrow ends where the first one "
       "starts.")


def u(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


@figure("s14-06-ring", size=(5.2, 2.5), panels=2, ratios=(1.0, 1.0), alt=ALT)
def ring(a, b):
    a.circle((0.0, 0.0), R, color="ink", width=style.VECTOR)
    for deg in RING_DIRS:
        e = u(deg)
        spring_scale(a, R * e, L * e, s=0.5, w=0.14)
        a.circle(tuple((L + 0.06) * e), 0.06, color="ink", width=style.CTRL, fill="muted!40")
        a.label(tuple((L + 0.06) * e), rf"{RING_F:.1f}\,\mathrm{{N}}",
                pos="right" if deg == 90.0 else ("below left" if deg == 210.0 else "below right"), gap=4)

    p = np.array([0.0, -0.75])
    for k, deg in enumerate(RING_DIRS):
        q = p + K * RING_F * u(deg)
        b.arrow(tuple(p), tuple(q), color="ink", width=style.VECTOR)
        side = (0.0, 120.0, 240.0)[k]   # out of the triangle
        b.label(tuple((p + q) / 2), rf"{RING_F:.1f}\,\mathrm{{N}}", pos=side, gap=3)
        p = q
    b.point((0.0, -0.75), color="accent", r=2.2)
    b.label((0.0, -0.75), r"F_\text{net} = 0", pos="below", color="accent", gap=4)
