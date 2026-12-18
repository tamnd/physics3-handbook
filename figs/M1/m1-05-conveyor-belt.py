"""M1, Chapter 5, fig:conveyor-belt. Sand falls from a hopper onto a belt that the motor keeps at a constant speed."""

import random

from phb.figlib import WIDE, figure, style, tint

ALT = ("Sand falls straight down from a hopper onto a moving belt. The belt runs to the right at the speed v over "
       "two rollers, and the motor pushes it with the force F. The sand on the belt moves with the belt.")


@figure("m1-05-conveyor-belt", size=(WIDE, 2.2), alt=ALT)
def belt(c):
    # the hopper
    c.polygon([(0.6, 3.4), (2.2, 3.4), (1.6, 2.5), (1.2, 2.5)], color="ink", fill=tint("muted", 0.8))
    c.text((1.4, 3.75), "sand")
    rng = random.Random(4)
    for _ in range(26):
        x, y = 1.25 + 0.3 * rng.random(), 1.0 + 1.4 * rng.random()
        c.circle((x, y), 0.035, color="series3", width=style.CTRL, fill=tint("series3", 0.4))
    c.arrow((2.0, 2.2), (2.0, 1.3), color="muted", width=style.CTRL, label="\\dot{m}", pos="right")
    # the belt over two rollers
    for x in (0.4, 6.4):
        c.circle((x, 0.5), 0.3, color="ink", width=style.CTRL, fill=tint("ink", 0.8))
        c.point((x, 0.5), r=1.0)
    c.segment((0.4, 0.8), (6.4, 0.8), color="ink", width=style.CURVE)
    c.segment((0.4, 0.2), (6.4, 0.2), color="ink", width=style.CURVE)
    # the sand on the belt: a layer that starts under the hopper
    c.polygon([(1.1, 0.8), (1.6, 0.97), (6.2, 0.97), (6.2, 0.8)], color="series3", width=style.CTRL,
              fill=tint("series3", 0.6))
    c.arrow((3.2, 1.35), (4.6, 1.35), color="series2", label="v", pos="above")
    # the push of the motor on the belt, through the roller
    c.arrow((6.75, 0.5), (7.75, 0.5), color="series1", width=1.2, label="F", pos="above")
    c.text((6.4, -0.1), "motor", pos="below")
