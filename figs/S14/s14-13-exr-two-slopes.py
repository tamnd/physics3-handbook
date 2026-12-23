"""S14, Chapter 13, fig:nla-exr-two-slopes (exr:nla-two-slopes). A wedge with two smooth faces of the same rise h =
0.60 m: the left face L_1 = 1.00 m long (base 0.80 m), the right face L_2 = 0.75 m long (base 0.45 m) (TS_* of
_s14_13c.py), drawn to scale. A block m_1 on the left face and a block m_2 on the right face are tied by a string over
a pulley at the top. A dashed line marks the height h. No forces (the reader draws those).
"""

import math

import numpy as np
from _s14_13c import TS_D1, TS_D2, TS_H, TS_L1, TS_L2

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TS_H, TS_L1, TS_L2) == (0.60, 1.00, 0.75)

ALT = ("A wedge seen from the side, with a long gentle face on the left, marked L 1, and a short steep face on the "
       "right, marked L 2. The two faces meet at the top, where a pulley sits. A dashed line from the top down to the "
       "base is marked h. A block, marked m 1, sits on the left face, and a block, marked m 2, sits on the right face. "
       "A string runs from each block up along its face and over the pulley.")

S = 1.8                  # units of the drawing for each metre
BW, BH = 0.3, 0.2        # the blocks
R = 0.07                 # the pulley


@figure("s14-13-exr-two-slopes", size=(4.4, 1.75), alt=ALT)
def two_slopes(c):
    h, d1, d2 = S * TS_H, S * TS_D1, S * TS_D2
    apex = np.array([0.0, h])
    c.path([(-d1, 0.0), (d2, 0.0), tuple(apex)], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    ph.ground(c, -d1 - 0.2, d2 + 0.2, 0.0)
    left = ph.Slope(np.array([-d1, 0.0]), math.degrees(math.atan2(h, d1)), S * TS_L1, 1)
    right = ph.Slope(np.array([d2, 0.0]), math.degrees(math.atan2(h, d2)), S * TS_L2, -1)
    b1 = ph.block_on(c, left, 0.5 * left.length, w=BW, h=BH, label="m_1")
    b2 = ph.block_on(c, right, 0.45 * right.length, w=BW, h=BH, label="m_2")
    o = apex + (0.0, BH / 2 + 0.01)
    c.path([tuple(apex), tuple(o)], color="ink", width=ph.PART)
    pul = ph.pulley(c, tuple(o), r=R)
    ph.rope_over(c, pul, tuple(b1.side("right")), tuple(b2.side("left")))
    c.path([tuple(apex), (0.0, 0.0)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((0.0, 0.4 * h), "h", pos="right", gap=3)
    c.label(tuple(left.at(0.22 * left.length, 0.0)), "L_1", pos="below right", gap=3)
    c.label(tuple(right.at(0.2 * right.length, 0.0)), "L_2", pos="below left", gap=3)
    c.view(-d1 - 0.25, d2 + 0.25, -0.2, h + 0.3)
