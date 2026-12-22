"""S14, Chapter 1, fig:msr-lab-setup. The set-up of the stopwatch lab (not to scale).

A tap of a ruler pushes a ball off the edge of a table; the ball falls to a hard floor. A phone on the floor, about
1 m from the place where the ball lands, runs the acoustic stopwatch of phyphox: the tap starts it and the hit on the
floor stops it. A person times the same fall by hand with a second phone. h is the height of the table top.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H = 1.5           # the height of the table top in the drawing (not to scale)
EDGE = 1.6        # x of the edge of the table
R = 0.09          # the radius of the ball

ALT = ("A table on a floor, seen from the side. A ball sits on the right edge of the table top, and a ruler lies on "
       "the table behind it. A dashed curve shows the path of the ball down to the floor. A phone lies on the floor "
       "to the right of the place where the ball lands. A person stands at the right with a second phone in the "
       "hand. A dimension line at the left of the table gives the height h.")


@figure("s14-01-lab-setup", size=(4.8, 2.4), alt=ALT)
def setup(c):
    ph.ground(c, -0.6, 4.6, 0.0)
    c.path([(0, H), (EDGE, H), (EDGE, H - 0.08), (0, H - 0.08)], color="ink", width=style.VECTOR, closed=True,
           fill="muted")
    for x in (0.12, EDGE - 0.12):
        c.path([(x, H - 0.08), (x, 0)], color="ink", width=style.CURVE)
    ph.ball(c, (EDGE - R, H + R), r=R, color="accent")
    c.path([(EDGE - 1.0, H + 0.03), (EDGE - 2 * R - 0.03, H + 0.03)], color="ink", width=2.0)
    c.arrow((EDGE - 0.55, H + 0.16), (EDGE - 0.27, H + 0.16), color="ink", width=style.CTRL)
    c.text((EDGE - 0.85, H + 0.05), "ruler", pos="above")
    # the path of the ball: a short push, then a fall to the floor
    v, g = 1.3, 9.81 * H / 0.76
    tf = np.sqrt(2 * H / g)
    ts = np.linspace(0, tf, 60)
    xs, ys = EDGE - R + v * ts, H + R - g * ts ** 2 / 2
    land = xs[-1]
    c.path(np.stack([xs, np.maximum(ys, R)], axis=1), color="accent", width=style.CTRL, dash="dashed")
    c.circle((land, R), R, color="accent", width=style.CTRL, dash="dashed")
    c.text((EDGE - R, H + 2 * R), "ball", pos="above")
    ph.dimension(c, (-0.3, 0), (-0.3, H), "h")
    # the phone with the acoustic stopwatch, on the floor
    px = land + 0.9
    c.path([(px - 0.25, 0), (px + 0.25, 0), (px + 0.25, 0.06), (px - 0.25, 0.06)], color="ink", width=style.VECTOR,
           closed=True, fill="accent!30")
    c.text((px, 0.06), "acoustic stopwatch", pos="above")
    hand = ph.person(c, (4.2, 0), h=1.9, arm=150)
    c.path([hand + (-0.05, -0.08), hand + (0.05, -0.08), hand + (0.05, 0.08), hand + (-0.05, 0.08)], color="ink",
           width=style.CTRL, closed=True, fill="ink")
    c.text((4.2, 1.95), "hand timer", pos="above")
