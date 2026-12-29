"""Q3, Chapter 1, fig:sym-ex-coil. A ring with a current and a compass needle in its middle, in front of a mirror parallel to its axis.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG, page  # noqa: E402

ALT = ("On the left a ring of wire lies flat and is seen a little from above. An arrow marked I on its front side points to the right. In its middle stands a needle that points up along the "
       "dashed axis of the ring. On the right a double vertical line is the mirror. The space behind the mirror is empty.")


def put(t, z=0.0):
    return page((1.5 * math.cos(t * DEG), 1.5 * math.sin(t * DEG), z), turn=0, lift=24)


@figure("q3-01-ex-coil", size=(0.85 * FULL, 2.2), alt=ALT)
def coil(c):
    c.segment((0, -1.15), (0, 1.55), color="muted", width=style.CTRL, dash="dashed")
    c.path([put(t) for t in range(0, 361, 4)], color="ink", width=1.5 * style.CURVE)
    c.path([put(t) for t in range(-24, 11, 2)], color="accent", width=1.5 * style.CURVE)
    c.arrow(put(8), put(16), color="accent", width=1.5 * style.CURVE)
    c.label(put(16), "I", pos="below", color="accent", gap=6)
    c.region([(-0.13, 0), (0.13, 0), (0, 0.8)], color="accent", k=0.4, edge="ink")
    c.region([(-0.13, 0), (0.13, 0), (0, -0.4)], color="muted", k=0.7, edge="ink")
    for x in (3.0, 3.1):
        c.segment((x, -1.3), (x, 1.6), color="ink", width=style.AXIS)
    c.text((3.05, -1.3), "mirror", pos="below", size="footnotesize")
    c.view(-2.1, 6.4, -1.75, 1.7)
