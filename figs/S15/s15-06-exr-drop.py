"""S15, Chapter 6, fig:imp-exr-drop (exr:imp-drop), with up positive. Two balls of 0.060 kg fall onto a hard floor
and hit it at 5.0 m/s (DR_* of _s15_06c.py). (a) The rubber ball: before, it moves down at 5.0 m/s; after, it moves
up at 4.0 m/s. (b) The ball of clay: before, the same; after, it lies flattened on the floor at rest. Velocities are
open arrows beside the balls, at KV units for each m/s. A thin upward arrow marks the positive direction.
"""

import numpy as np

from _s15_03a import open_arrow
from _s15_06c import DR_VB, DR_VI

from phb.figlib import figure, style
from phb.figlib import physics as ph

KV, R = 0.085, 0.12
XB, XA, Y = 0.2, 1.4, 0.95          # the x of the balls before and after, the height of a ball in the air
assert (DR_VI, DR_VB) == (-5.0, 4.0)

ALT = ("Two panels, each with a hard floor and two drawings, before on the left and after on the right. In (b), a "
       "thin arrow pointing up is marked positive. (a) Rubber ball: before, the ball is above the floor with an open "
       "arrow pointing down, marked 5.0 m/s; after, the ball is above the floor with a shorter open arrow pointing "
       "up, marked 4.0 m/s. (b) Clay ball: before, the same as in (a); after, the ball lies flattened on the floor, "
       "marked v = 0.")


def before(c):
    c.text((XB, 1.55), "before", pos="center")
    ph.ball(c, (XB, Y), R)
    x = XB + 0.2
    open_arrow(c, (x, Y + 0.2), (x, Y + 0.2 + KV * DR_VI))
    c.label((x + 0.07, Y + 0.2 + KV * DR_VI / 2), r"5.0\,\mathrm{m/s}", pos="right", gap=2)


@figure("s15-06-exr-drop", size=(4.0, 1.75), panels=2, ratios=(1.0, 1.0), alt=ALT)
def drop(a, b):
    a.caption = "rubber ball"
    b.caption = "clay ball"
    for p in (a, b):
        ph.ground(p, -0.1, 2.35, 0.0)
        before(p)
        p.text((XA, 1.55), "after", pos="center")
    ph.ball(a, (XA, Y), R)
    x = XA + 0.2
    open_arrow(a, (x, Y - 0.15), (x, Y - 0.15 + KV * DR_VB))
    a.label((x + 0.07, Y - 0.15 + KV * DR_VB / 2), r"4.0\,\mathrm{m/s}", pos="right", gap=2)
    t = np.linspace(0, np.pi, 41)
    blob = [(XA + 0.2 * np.cos(u), 0.09 * np.sin(u)) for u in t]
    b.region(blob, color="muted", k=0.8)
    b.path(blob, color="ink", width=style.VECTOR, closed=True)
    b.label((XA, 0.16), "v = 0", pos="above", gap=2)
    b.path([(2.1, 0.4), (2.1, 0.85)], color="ink", width=style.AXIS, arrow="->")
    b.text((2.1, 0.85), "positive", pos="above", gap=3)
