"""E1, Chapter 10, fig:far-predict. Three pipes and three magnets: the question of the chapter.

Three upright pipes of the same size, not to scale: plastic, copper, and copper with a narrow cut along its whole
length (drawn as a thin gap on the front of the pipe). The same magnet, north pole down, waits at the mouth of each
pipe and is dropped at the same time (the dashed arrows).
"""

import numpy as np
from _e1_10 import magnet, ring_points

from phb.figlib import WIDE, figure, style, tint

R, H = 0.32, 2.3              # the radius and the height of a pipe in the drawing
TILT = 0.3
XC = (0.0, 1.35, 2.7)         # the axes of the three pipes
GAP = 0.025                   # half the width of the cut
assert XC[1] - XC[0] > 2 * R + 0.5 and XC[2] - XC[1] > 2 * R + 0.5      # room for the words between the pipes

ALT = ("Three upright pipes of the same size side by side, marked plastic, copper, and copper, cut. The third pipe "
       "has a thin gap along its whole length on its front. Above the mouth of each pipe the same magnet waits, "
       "north pole down, with a dashed arrow down beside it.")


def pipe(c, x, fill, cut=False):
    """An upright pipe seen from a little above: the body from y = 0 to y = H and the open top ellipse."""
    t, top, depth = ring_points((x, H), R, axis="y", tilt=TILT)
    _, bot, _ = ring_points((x, 0.0), R, axis="y", tilt=TILT)
    front = bot[depth >= 0]                                   # the near half of the bottom edge, x from +R to -R
    body = np.concatenate([[(x - R, H)], [(x + R, H)], front])
    c.polygon(body, fill=fill, color="ink", width=style.CURVE)
    c.path(top, color="ink", width=style.CURVE, closed=True, fill=tint("muted", 0.82))
    c.path(top[depth >= 0], color="ink", width=style.CURVE)
    if cut:
        y0, y1 = H - TILT * R, -TILT * R                    # the front line from the rim to the bottom
        c.polygon([(x - GAP, y0), (x + GAP, y0), (x + GAP, y1), (x - GAP, y1)], fill="white", color="white",
                  width=0.1)
        for s in (-1, 1):
            c.segment((x + s * GAP, y0), (x + s * GAP, y1), color="ink", width=style.CONSTR)


@figure("e1-10-predict", size=(WIDE, 3.0), alt=ALT)
def predict(c):
    for x, fill, word, cut in zip(XC, ("white", tint("muted", 0.6), tint("muted", 0.6)),
                                  ("plastic", "copper", "copper, cut"), (False, False, True), strict=True):
        pipe(c, x, fill, cut)
        magnet(c, (x, H + 0.45), length=0.5, width=0.4, angle=-90)
        c.arrow((x + R + 0.18, H + 0.6), (x + R + 0.18, H + 0.05), color="ink", width=style.VECTOR, dash="dashed")
        c.text((x, -TILT * R - 0.12), word, pos="below", size="small")
