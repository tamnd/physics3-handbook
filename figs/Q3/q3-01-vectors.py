"""Q3, Chapter 1, fig:sym-vectors. A particle on a circle with its place, its momentum and its angular momentum, before and after the inversion.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG, page  # noqa: E402

LIFT, F0 = 28, 55
ALT = ("Two pictures of a flat circle seen a little from above. Picture a: the arrow r leads from the centre to a particle on the right side of the circle. "
       "The arrow p starts at the particle along the circle and points away from the reader. The arrow L points straight up from the centre. Picture b: the "
       "particle is on the opposite side, on the left, and r and p point the opposite ways. The arrow L points up as before.")


def put(v):
    return page(v, turn=0, lift=LIFT)


@figure("q3-01-vectors", size=(FULL, 2.1), panels=2, share=True, alt=ALT)
def vectors(a, b):
    r = (math.cos(F0 * DEG), math.sin(F0 * DEG), 0)
    p = (-0.95 * math.sin(F0 * DEG), 0.95 * math.cos(F0 * DEG), 0)
    up = r[0] * p[1] - r[1] * p[0]
    assert abs(up - 0.95) < 1e-9
    for c, s, words in ((a, 1, "before"), (b, -1, "after the inversion")):
        c.path([put((math.cos(t * DEG), math.sin(t * DEG), 0)) for t in range(0, 361, 4)], color="muted", width=style.AXIS)
        r1, p1 = tuple(s * v for v in r), tuple(s * v for v in p)
        assert abs(r1[0] * p1[1] - r1[1] * p1[0] - up) < 1e-9
        c.arrow((0, 0), put((0, 0, 1.15)), color="accent", width=style.CURVE)
        c.label(put((0, 0, 1.15)), r"\mathbf{L}", pos="right" if s > 0 else "left", color="accent", gap=5)
        q = put(r1)
        c.arrow((0, 0), q, color="ink", width=style.CURVE)
        c.label((0.5 * q[0], 0.5 * q[1]), r"\mathbf{r}", pos="below", gap=5)
        e = put(tuple(u + v for u, v in zip(r1, p1, strict=True)))
        c.arrow(q, e, color="ink", width=style.CURVE)
        c.label(e, r"\mathbf{p}", pos="above" if s > 0 else "below", gap=4)
        c.point(q, color="ink")
        c.point((0, 0), color="ink")
        c.view(-1.5, 1.5, -0.95, 1.2)
        c.caption = words
