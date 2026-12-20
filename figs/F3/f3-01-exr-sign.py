"""F3, Chapter 1, fig:vec-exr-sign. A sign of weight 120 N held by two cables at 30 and 45 degrees (@exr:vec-sign).

The two cables meet at a ring above the sign. The left one goes up to the left at 30 degrees to the horizontal, the
right one up to the right at 45 degrees, both to one ceiling; the figure shows the set-up, not the tensions.
"""

import math

import numpy as np
from _f3_01 import BODY, ring

from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 1.0                                              # the height of the ceiling above the ring
K = np.zeros(2)                                      # the ring
LEFT = np.array([-H / math.tan(math.radians(30)), H])
RIGHT = np.array([H / math.tan(math.radians(45)), H])
assert abs(math.degrees(math.atan2(LEFT[1], -LEFT[0])) - 30) < 1e-9
assert abs(math.degrees(math.atan2(RIGHT[1], RIGHT[0])) - 45) < 1e-9

ALT = ("A rectangular sign hangs from a short rope below a ring. Two cables hold the ring from the ceiling. The left "
       "cable goes up to the left at 30 degrees to the horizontal, the right cable up to the right at 45 degrees. "
       "Dashed horizontal lines from the ring mark the two angles. An arrow from the sign points down, labelled 120 "
       "N, the weight.")


@figure("f3-01-exr-sign", size=(3.6, 2.0), alt=ALT)
def sign(c):
    ph.ceiling(c, LEFT[0] - 0.25, RIGHT[0] + 0.25, H)
    for p in (LEFT, RIGHT):
        ph.rope(c, [K, p])
    c.helper(K, K + (-1.1, 0))
    c.helper(K, K + (0.85, 0))
    c.angle(K, LEFT, (-1, 0), label="30^\\circ", r=26)
    c.angle(K, (1, 0), RIGHT, label="45^\\circ", r=20)
    top, bot = -0.32, -0.82
    ph.rope(c, [K, (0, top)])
    c.polygon([(-0.65, top), (0.65, top), (0.65, bot), (-0.65, bot)], fill=BODY)
    ring(c, K, r=0.06)
    mid = np.array([0.0, (top + bot) / 2])
    c.arrow(mid, mid + (0, -0.85), color="accent", width=style.CURVE, label="120\\ \\mathrm{N}", pos="right")
