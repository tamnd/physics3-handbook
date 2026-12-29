"""S15, Chapter 11, fig:moi-rolling-wheel (sec:moi-rolling, eq:moi-rolling). A wheel that rolls to the right without
slipping, as the sum of two motions, with the velocities of the top, the centre and the bottom point seen from the
ground (the wheel of _s15_10a.py; no numbers). (a) The motion of the centre: all three points move at v to the
right. (b) The turn about the centre, clockwise: the top moves at omega r to the right, the bottom at omega r to the
left, the centre not at all. (c) The sum, with v = omega r: the top at 2v, the centre at v and the bottom at rest.
The arrows are to scale with each other.
"""

import numpy as np

from _s15_10a import wheel
from _s15_11b import turn_arrow

from phb.figlib import figure
from phb.figlib import physics as ph

R = 0.5                       # the radius of the wheel in the drawing
L = 0.64                      # the length of an arrow for the speed v, a little more than R

ALT = ("Three panels of the same wheel with spokes, each with dots at the top, the centre and the bottom. (a) "
       "Moving along: the wheel stands on a hatched floor, and an arrow of the same length points right from each "
       "of the three dots, each marked v. (b) Turning: there is no floor, and a curved arrow shows a clockwise "
       "turn, marked omega. An arrow points right from the top dot and an arrow of the same length points left "
       "from the bottom dot, each marked omega r. The centre has no arrow. (c) Rolling: the wheel stands on a "
       "hatched floor. An arrow twice as long as the others points right from the top dot, marked 2 v, and an "
       "arrow points right from the centre, marked v. The bottom dot, where the wheel touches the floor, has no "
       "arrow and is marked 0.")


def scene(c, top, mid, bottom, floor=True):
    """The wheel with its centre at (0, R) and three points; top, mid and bottom are (arrow length, label)."""
    o = np.array([0.0, R])
    if floor:
        ph.ground(c, -0.75, 0.75, 0.0)
    wheel(c, o, R, spokes=12, hub=0.06)
    for y, (k, lab) in zip((2 * R, R, 0.0), (top, mid, bottom)):
        p = np.array([0.0, y])
        if k:
            q = p + (k, 0.0)
            c.arrow(tuple(p), tuple(q), color="accent")
            side = "right" if k > 0 else "left"
            c.label(tuple(q), lab, pos=("above " + side) if (floor and y == 0.0) else side, gap=2)
        elif lab:
            c.label(tuple(p), lab, pos="below", gap=9)
        c.point(tuple(p), r=1.6)
    c.view(-1.1, 1.65, -0.42, 1.12)


@figure("s15-11-rolling-wheel", size=(4.8, 1.75), panels=3, share=False, alt=ALT)
def rolling_wheel(a, b, c):
    a.caption = "moving along"
    scene(a, (L, "v"), (L, "v"), (L, "v"))
    b.caption = "turning"
    scene(b, (L, r"\omega r"), (0.0, None), (-L, r"\omega r"), floor=False)
    turn_arrow(b, (0.0, R), R + 0.13, -70.0, -20.0, ccw=False)
    b.label(tuple(np.array([0.0, R]) + (R + 0.13) * np.array([0.7071, -0.7071])), r"\omega", pos="below right", gap=2)
    c.caption = "rolling"
    scene(c, (2 * L, "2v"), (L, "v"), (0.0, "0"))
