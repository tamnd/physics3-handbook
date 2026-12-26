"""F1, Chapter 12, fig:san-exr-incline (exr:san-incline). The free-body diagram of a block that slides down a slope
of angle theta with friction: its weight m g, the normal force N out of the slope, and the friction mu N up the
slope, against the motion. The arrow of the velocity, down the slope, is thin and grey. The forces are drawn for
theta = 30 degrees and mu = 0.30, with m g = 1.2 inches, so N = m g cos theta and mu N to scale. The weight and
the normal force start at the centre of the block, and the friction at the middle of its face up the slope, so that
the short arrow shows outside the block.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ANGLE, MU, W = 30.0, 0.30, 1.2
N = W * math.cos(math.radians(ANGLE))
BW = 0.5                         # the width of the block, along the slope

ALT = ("A wedge rising to the right at the angle theta, with a block on its slope. From the centre of the block two "
       "arrows: the weight m g straight down and the normal force N at right angles out of the slope. A shorter "
       "arrow mu N starts at the face of the block and points up the slope. A thin grey arrow beside the block, "
       "marked v, points down the slope.")


@figure("f1-12-exr-incline", size=(WIDE, 2.6), alt=ALT)
def exr_incline(c):
    s = ph.incline(c, foot=(0.2, 0.3), base=3.6, angle=ANGLE)
    b = ph.block_on(c, s, 1.8, BW, 0.32)
    c.label(b.center + 0.14 * s.u, "m", pos="center")   # beside the centre, clear of the arrows that start there
    ph.force(c, b.center, (0, -W), "m g", kind="weight")
    ph.force(c, b.center, N * s.n, "N", kind="normal")
    ph.force(c, b.center + BW / 2 * s.u, MU * N * s.u, r"\mu N", kind="friction")
    p = s.at(1.25, 0.65)
    c.arrow(p, p - 0.6 * s.u, color="muted", width=style.VECTOR, label="v")
