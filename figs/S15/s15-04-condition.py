"""S15, Chapter 4, fig:cen-condition (sec:cen-mechanical-energy). A block slides down a curved fixed track, drawn
in two panels. (a) A smooth track: the weight F_g down from the middle of the block, the normal force F_N from the
middle of its bottom, perpendicular to the track (a right-angle mark), and the velocity v as an open arrow along the
track from the front. (b) A rough track: the same, with the kinetic friction F_{f,k} back along the track from the
lower back corner. No numbers: the arrows show directions only.
"""

import math

import numpy as np

from _s15_03a import open_arrow, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 2.2          # the run of the track
BW, BH = 0.34, 0.22
XB = 1.0         # the block stands here


def y(x):
    return 0.2 + 0.55 * (1 + math.cos(math.pi * x / L))


def slope(x):
    return math.degrees(math.atan(-0.55 * math.pi / L * math.sin(math.pi * x / L)))


ALT = ("Two panels, each with a small block on a curved track that runs down from upper left to lower right over a "
       "light shaded base. From the middle of the block a solid arrow points straight down, marked F g. From the "
       "middle of the bottom of the block a solid arrow points away from the track at a right angle to it, marked "
       "F N, with a small square mark of the right angle. An open arrow from the front of the block points down "
       "along the track, marked v. (a) smooth track. (b) rough track: a further solid arrow points back up along "
       "the track from the lower back corner of the block, marked F f k.")


def panel(c, rough):
    xs = np.linspace(0.0, L, 80)
    pts = [(x, y(x)) for x in xs]
    c.path(pts + [(L, 0.0), (0.0, 0.0)], color=None, closed=True, fill="muted!20", layer=1)
    c.path(pts, color="ink", width=style.CURVE)
    c.path([(0.0, 0.0), (L, 0.0)], color="ink", width=style.AXIS)
    t = slope(XB)
    u, n = unit(t), unit(t + 90)
    p = np.array([XB, y(XB)])
    b = ph.block(c, tuple(p + BH / 2 * n), BW, BH, angle=t)
    c.right_angle(tuple(p), tuple(p + n), tuple(p + u))
    tip = ph.force(c, tuple(p), 0.5 * n, kind="normal")
    c.label(tuple(tip), r"F_N", pos="above right", gap=2, color="series3")
    tip = ph.force(c, tuple(b.center), (0.0, -0.62), kind="weight")
    c.label(tuple(tip), r"F_g", pos="left", gap=3, color="series1")
    front = b.side("right")
    open_arrow(c, front + 0.05 * u, front + 0.55 * u, w=0.03, head=0.11)
    c.label(tuple(front + 0.55 * u), r"v", pos="above right", gap=3)
    if rough:
        back = b.corner("bottom left")
        tip = ph.force(c, tuple(back), -0.38 * u, kind="friction")
        c.label(tuple(tip), r"F_{f,k}", pos="above left", gap=2, color="series2")


@figure("s15-04-condition", size=(5.2, 1.9), panels=2, alt=ALT)
def condition(a, b):
    a.caption = "smooth track"
    panel(a, False)
    b.caption = "rough track"
    panel(b, True)
