"""M1, Chapter 2, fig:rain-on-car.

Rain from the ground and from a car (ex:rain-on-car). The drops fall straight down at v_R = 6.5 m/s and the car moves
at v_C = 25 m/s. (a) In the frame of the ground the streaks are vertical. (b) In the frame of the car the drops move
at v_RC = v_R - v_C, of size sqrt(25^2 + 6.5^2) = 25.8 m/s, at arctan(25/6.5) = 75.4 degrees from the vertical. The
arrows are to scale, 10 m/s to 1 unit.
"""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

VR, VC, K = 6.5, 25.0, 0.1
BETA = math.degrees(math.atan2(VC, VR))
assert abs(BETA - 75.4) < 0.05 and abs(math.hypot(VC, VR) - 25.8) < 0.05

ALT = ("Two panels. Left, in the frame of the ground: short vertical streaks of rain fall above a car, an arrow v R "
       "points down, and an arrow v C on the car points to the right. Right, in the frame of the car: the streaks "
       "slant down toward the back of the car, and a triangle of arrows shows v R down, minus v C to the left, and "
       "their sum v RC, 75.4 degrees from the vertical.")

DROPS = [(-1.3, 2.3), (-0.6, 2.6), (0.2, 2.2), (0.9, 2.6), (1.5, 2.3), (-1.0, 1.8), (0.5, 1.7), (1.4, 1.75),
         (2.2, 2.0), (-0.1, 2.6), (2.4, 2.6)]
TOP = np.array([2.7, 3.55])      # where the arrows start


def car(c):
    ph.ground(c, -2.0, 3.0, 0.0)
    b = ph.cart(c, (0.3, 0), w=2.4, h=0.55)
    top = b.side("top")[1]
    c.polygon([(-0.6, top), (1.0, top), (0.75, top + 0.42), (-0.45, top + 0.42)], color="ink", width=0.6,
              fill="white")
    return b


@figure("m1-02-rain-on-car", size=(FULL - 0.5, 2.4), panels=2, alt=ALT)
def rain(a, b):
    car(a)
    for x, y in DROPS:
        a.segment((x, y), (x, y - 0.25), color="muted", width=0.6)
    a.vector(TOP, (0, -K * VR), label=r"\mathbf{v}_\mathrm{R}", pos="right")
    a.vector((-0.9, -0.45), (K * VC, 0), color="ink", width=1.0, label=r"\mathbf{v}_\mathrm{C}", pos="right")
    a.caption = "frame of the ground"
    car(b)
    d = np.array([-VC, -VR]) / math.hypot(VC, VR)
    for x, y in DROPS:
        b.segment((x, y), (x + 0.45 * d[0], y + 0.45 * d[1]), color="muted", width=0.6)
    p = TOP
    tip = ph.tip_to_tail(b, p, [(0, -K * VR), (-K * VC, 0)],
                         labels=[r"\mathbf{v}_\mathrm{R}", r"-\mathbf{v}_\mathrm{C}"], total=r"\mathbf{v}_\mathrm{RC}")
    assert np.allclose(tip, (-K * VC, -K * VR))
    b.angle(p, p + tip, p + (0, -1), label=r"\beta", r=10)
    b.caption = "frame of the car"
