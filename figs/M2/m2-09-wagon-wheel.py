"""M2, Chapter 9, fig:fou-wagon-wheel. A wheel with four spokes turns 80 degrees forward between two frames of a film.
Because the wheel looks the same after a turn of 90 degrees, the eye matches each spoke with the nearest one in the
next frame, which is 10 degrees behind: the wheel seems to turn slowly backward. One spoke is marked."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three frames of a wheel with four spokes, one spoke drawn in colour. From frame to frame the coloured spoke "
       "turns 80 degrees counterclockwise. In frames 2 and 3 a grey copy of the first spokes is drawn, and a short "
       "arrow shows that the nearest spoke sits 10 and then 20 degrees clockwise of a first spoke, so the wheel "
       "seems to turn backward by 10 degrees a frame.")

STEP = 80.0


@figure("m2-09-wagon-wheel", size=(FULL, 1.8), alt=ALT)
def wagon(c):
    r = 1.6
    for k in range(3):
        cx, cy = 2.2 + 4.5 * k, 2.1
        c.circle((cx, cy), r, color="ink", width=style.CURVE)
        th0 = 90.0 + STEP * k
        if k > 0:
            for j in range(4):
                th = math.radians(90.0 + 90 * j)
                c.segment((cx, cy), (cx + r * math.cos(th), cy + r * math.sin(th)), color="light",
                          width=style.VECTOR, dash="dashed")
        for j in range(4):
            th = math.radians(th0 + 90 * j)
            col = "accent" if j == 0 else "ink"
            c.segment((cx, cy), (cx + r * math.cos(th), cy + r * math.sin(th)), color=col,
                      width=style.CURVE if j == 0 else style.VECTOR)
        c.point((cx, cy), color="ink", r=1.5)
        c.label((cx, cy - r), f"\\text{{frame {k + 1}}}", pos="below", gap=3)
        if k > 0:
            # the nearest spoke to the top is 10k degrees clockwise of it
            a0, a1 = 90.0, 90.0 - 10.0 * k
            ts = np.radians(np.linspace(a0, a1, 12))
            rr = r + 0.3
            c.path([(cx + rr * math.cos(t), cy + rr * math.sin(t)) for t in ts], color="ink", width=style.CTRL,
                   arrow="->")
            c.label((cx + rr * math.cos(ts[-1]), cy + rr * math.sin(ts[-1])), f"-{10 * k}^\\circ", pos="right",
                    gap=2)
    assert (STEP + 45) % 90 - 45 == -10
