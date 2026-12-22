"""S14, Chapter 9, fig:wgt-exr-zero-g (exr:wgt-zero-g, made up, not to scale). The path of a plane that flies a hump
to train astronauts: level flight, a pull-up (an arc of a circle of radius R and a straight climb at 45 degrees), the
hump (a parabola whose slope is +1 and -1 at its ends, so the path is smooth), the mirror image of the pull-up, and
level flight again. Short arrows show the acceleration of the plane: up in the two pull-ups, down at three places on
the hump. The words: pull-up, free fall about 22 s (ZG_T of _s14_09c), pull-up. One canvas in inches.
"""

import math

import numpy as np

from _s14_09c import ZG_T

from phb.figlib import figure
from phb.figlib import physics as ph

XM, YT, HW = 2.3, 1.75, 0.9   # the top of the hump and its half width
Y0, R = 0.35, 1.0             # the level flight and the radius of the arc
YE = YT - HW ** 2 / (2 * HW)  # the ends of the hump, where the slope is 1
L = 0.26                      # the length of the arrows of the acceleration

assert ZG_T == 22.0


def path():
    """The points of the path from left to right."""
    rise = YE - Y0 - R * (1 - math.sqrt(0.5))
    x_arc_end = XM - HW - rise
    cx, cy = x_arc_end - R * math.sqrt(0.5), Y0 + R
    left = [(cx - 0.75, Y0)]
    left += [(cx + R * math.cos(t), cy + R * math.sin(t)) for t in np.linspace(-math.pi / 2, -math.pi / 4, 30)]
    hump = [(x, YT - (x - XM) ** 2 / (2 * HW)) for x in np.linspace(XM - HW, XM + HW, 60)]
    right = [(2 * XM - x, y) for x, y in reversed(left)]
    return left, hump, right, (cx, cy)


ALT = ("The path of a plane across the drawing from left to right, with an arrow at its right end. It flies level, "
       "curves up into a straight climb, flies over a smooth hump, dives down in a straight line, curves out and flies "
       "level again. The curve and the climb at each side are marked pull-up, with a short arrow pointing up. The hump "
       "is marked free fall, about 22 s, with three short arrows pointing down from it.")


@figure("s14-09-exr-zero-g", size=(4.9, 1.9), alt=ALT)
def zero_g(c):
    left, hump, right, (cx, cy) = path()
    pts = left + [hump[0]] + hump + [right[0]] + right
    c.path(pts[:-1], color="ink", width=1.2)
    c.path([pts[-2], pts[-1]], color="ink", width=1.2, arrow="->")
    for x in (XM - 0.55, XM, XM + 0.55):
        y = YT - (x - XM) ** 2 / (2 * HW)
        c.arrow((x, y - 0.05), (x, y - 0.05 - L), color="accent")
    c.text((XM, YT + 0.04), "free fall, about 22 s", pos="above", gap=3)
    for s in (-1, 1):
        px, py = XM + s * (cx + R * math.cos(-1.2) - XM), cy + R * math.sin(-1.2)
        c.arrow((px, py + 0.06), (px, py + 0.06 + L), color="accent")
        c.text((px, Y0 - 0.06), "pull-up", pos="below", gap=3)
