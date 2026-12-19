"""M1, Chapter 2, fig:exr-rain-streaks.

The side window of a train in the rain (exr:rain-streaks). The train moves to the right at v_T; the streaks of the drops
on the glass slant back at the angle beta = 66 degrees from the vertical. The drawing gives the problem only.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure

BETA = 66.0
U = np.array([-math.sin(math.radians(BETA)), -math.cos(math.radians(BETA))])

ALT = ("The side window of a train, a rounded rectangle. An arrow v T above it points to the right. On the glass, "
       "parallel streaks of rain slant down toward the left, the back of the train, at the angle beta from a dashed "
       "vertical line.")


@figure("m1-02-exr-rain-streaks", size=(WIDE, 2.2), alt=ALT)
def window(c):
    c.rounded_rect(0, 0, 4.0, 2.2, 0.25, color="ink", width=1.0)
    for x, y in ((1.3, 1.9), (2.2, 1.8), (3.1, 1.95), (3.7, 1.5), (1.7, 1.2), (2.8, 1.1), (3.6, 0.8), (2.0, 0.6)):
        c.segment((x, y), np.array([x, y]) + 0.9 * U, color="muted", width=0.7)
    p = np.array([3.0, 1.6])
    c.segment(p, p + 1.2 * U, color="accent", width=1.0)
    c.helper(p, p + (0, -1.0))
    c.angle(p, p + U, p + (0, -1), label=r"\beta", r=24)
    c.arrow((1.2, 2.55), (2.6, 2.55), color="ink", width=1.0, label=r"\mathbf{v}_\mathrm{T}", pos="right")
