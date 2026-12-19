"""E1, Chapter 7, fig:mag-jumping-wire. A wire on a swing between the poles of a magnet, seen along the wire.

The magnet lies on its side: the pole N above, S below, so B points down the page, B = -B y. The wire is a
horizontal rod hung on two threads from a bar above; the threads hang at the ends of the rod, in front of and
behind the magnet. (a) No current: the rod hangs straight down. (b) The current out of the page, I = I z:
F = I l (z cross -y) = +I l B x, to the right, and the swing turns to the right by about 20 degrees.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph
from _e1_07 import outof

assert np.cross([0, 0, 1.0], [0, -1.0, 0])[0] > 0        # current out of the page, B down: force to the right
PIVOT = np.array([0.0, 2.2])
LEN = 2.2

ALT = ("Two panels, each a view along a wire hung on a swing between the poles of a magnet, N above and S below. "
       "Arrows of the field B point down from N to S. In the first panel there is no current and the wire hangs "
       "straight down. In the second, a current flows out of the page, shown by a dot in a circle, and the swing "
       "has turned to the right; an arrow F to the right shows the force on the wire.")


def magnet(c):
    for y0, y1, name in ((0.55, 1.15, "N"), (-1.15, -0.55, "S")):
        c.polygon([(-1.0, y0), (1.0, y0), (1.0, y1), (-1.0, y1)], fill=tint("ink", 0.85), color="ink",
                  width=style.VECTOR)
        c.text((-0.7, (y0 + y1) / 2), name, pos="center")
    c.path([(1.0, 1.15), (1.6, 1.15), (1.6, -1.15), (1.0, -1.15)], color="ink", width=style.VECTOR)
    for x in (-0.75, 0.75):
        c.arrow((x, 0.5), (x, -0.5), color="accent", width=style.VECTOR)
    c.label((-0.75, 0.0), r"\mathbf{B}", pos="left", color="accent")
    c.segment((-0.4, PIVOT[1]), (0.4, PIVOT[1]), color="ink", width=2.0)


@figure("e1-07-jumping-wire", size=(FULL * 0.85, 2.4), panels=2, share=True, alt=ALT)
def jumping(a, b):
    magnet(a)
    p = PIVOT + LEN * np.array([0.0, -1.0])
    a.segment(PIVOT, p, color="ink", width=style.CTRL)
    a.circle(p, 0.09, color="ink", width=style.VECTOR, fill="white")
    a.label((p[0], p[1] - 0.12), "I = 0", pos="below")
    a.caption = "no current"
    magnet(b)
    t = math.radians(12)
    p = PIVOT + LEN * np.array([math.sin(t), -math.cos(t)])
    b.segment(PIVOT, PIVOT + LEN * np.array([0.0, -1.0]), color="muted", width=style.CONSTR, dash="dashed")
    b.segment(PIVOT, p, color="ink", width=style.CTRL)
    outof(b, p, r=0.09, color="ink")
    b.label((p[0], p[1] - 0.12), "I", pos="below")
    ph.force(b, p + (0.12, 0), (0.5, 0), r"\mathbf{F}", pos="above")
    b.caption = "current out of the page"
