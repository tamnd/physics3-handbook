"""M2, Chapter 4, fig:cpl-double-pendulum. The two modes of the double pendulum with equal masses and equal threads
(eq:cpl-double-pendulum), at the instant of largest displacement. (a) The slow mode, x2/x1 = 1 + sqrt2 = 2.41.
(b) The fast mode, x2/x1 = 1 - sqrt2 = -0.41. The displacements are drawn about ten times larger than a small
angle of the model; the dotted line is the vertical through the pivot."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two drawings of a double pendulum hanging from a ceiling, with a dotted vertical line through the pivot. "
       "Left, the slow mode: both bobs are displaced to the right, the lower one about two and a half times as far "
       "as the upper one, so the two threads lean the same way. Right, the fast mode: the upper bob is displaced to "
       "the right and the lower bob a little to the left of the vertical, so the threads make a zigzag. The "
       "displacements x 1 and x 2 are marked with double arrows.")

L = 1.9


def panel(c, px, x1, x2, title):
    py = 5.0
    ph.ceiling(c, px - 1.1, px + 1.1, py)
    c.path([(px, py), (px, py - 2 * L - 0.3)], color="muted", width=0.4, dash="dotted")
    b1 = (px + x1, py - math.sqrt(L * L - x1 * x1))
    d = x2 - x1
    b2 = (px + x2, b1[1] - math.sqrt(L * L - d * d))
    c.path([(px, py), b1, b2], color="ink", width=0.7)
    ph.ball(c, b1, 0.16)
    ph.ball(c, b2, 0.16)
    for b, lab in ((b1, "x_1"), (b2, "x_2")):
        ph.dimension(c, (px, b[1] - 0.32), (b[0], b[1] - 0.32), None)
        if x2 < 0 and lab == "x_1":
            c.label((b[0] + 0.05, b[1] - 0.32), lab, pos="right")
        else:
            c.label(((px + b[0]) / 2, b[1] - 0.32), lab, pos="below")
    c.text((px - 1.7, py + 0.25), title, pos="right")


@figure("m2-04-double-pendulum", size=(FULL, 2.3), alt=ALT)
def double_pendulum(c):
    c.view(0, 10.6, 0.4, 5.4)
    a = 0.42
    panel(c, 2.6, a, a * (1 + math.sqrt(2)), "(a)")
    b = 0.75
    panel(c, 7.6, b, b * (1 - math.sqrt(2)), "(b)")
