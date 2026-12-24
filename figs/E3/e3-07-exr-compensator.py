"""E3, Chapter 7, exr:ifr-compensator. A Michelson, seen from above, not to scale, with a cover slip of thickness t
and index n across the arm of M1, along the normal: the light crosses it twice, on the way out and on the way back.
The beams out and back are drawn a little apart (by 2 E) so that both can be seen; the thickness of the slip is
drawn far too large. The answers of the exercise are not shown.
"""

import math

import numpy as np

from _e3_02 import glass
from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

E = 0.08
HP, TP = 0.38, 0.08
XL = -1.9
XM2, YM1, YSC = 1.9, 1.9, -1.35
YS0, YS1, SW = 0.8, 1.08, 0.42      # the slip: its faces and its half width
TAN = np.array([1.0, 1.0]) / math.sqrt(2)
NRM = np.array([1.0, -1.0]) / math.sqrt(2)
K = TP / 2 * math.sqrt(2)
assert HP / math.sqrt(2) < YS0 < YS1 < YM1

ALT = ("A Michelson interferometer seen from above, not to scale. A laser on the left sends light to the beam "
       "splitter BS. One beam goes up to the mirror M1, the other to the right to the mirror M2. A thin glass cover "
       "slip of thickness t and index n lies across the arm of M1. Arrows show the light crossing the slip on the way "
       "up and again on the way back down. The returning beams go down to the screen.")


@figure("e3-07-exr-compensator", size=(W(0.75), 2.6), alt=ALT)
def exr_compensator(c):
    a, b = -HP * TAN, HP * TAN
    h = TP / 2 * NRM
    pts = [a - h, b - h, b + h, a + h]
    glass(c, pts, k=0.7)
    c.polygon(pts, color="ink", width=style.CTRL)
    c.segment(a + h, b + h, color="ink", width=2.0)
    ph.surface(c, (XM2, -0.42), (XM2, 0.42))
    ph.surface(c, (K + 0.42, YM1), (K - 0.42, YM1))
    c.segment((K - 0.5, YSC), (K + 0.5, YSC), color="ink", width=1.6)
    c.text((K + 0.5, YSC), "screen", pos="right", gap=4)
    c.polygon([(XL - 0.75, E - 0.17), (XL, E - 0.17), (XL, E + 0.17), (XL - 0.75, E + 0.17)], color="ink",
              width=style.CTRL, fill="muted!45")
    c.text((XL - 0.375, E), "laser", pos="center")
    # the slip
    s = [(K - SW, YS0), (K + SW, YS0), (K + SW, YS1), (K - SW, YS1)]
    glass(c, s, k=0.55)
    c.polygon(s, color="ink", width=style.CTRL)
    ph.dimension(c, (K + SW, YS0), (K + SW, YS1), "t", offset=-0.22)
    c.label((K - SW, 0.5 * (YS0 + YS1)), "n", pos="left", gap=4)
    # the beams
    xo, xb = E + K, -E + K
    ray(c, (XL, E), (xo, E), at=0.55)
    ray(c, (xo, E), (XM2, E), at=0.6)
    ray(c, (XM2, -E), (xb, -E), at=0.4)
    ray(c, (xo, E), (xo, YS0), at=0.6)
    ray(c, (xo, YS0), (xo, YM1), at=0.6)
    ray(c, (xb, YM1), (xb, YS1), at=0.55)
    ray(c, (xb, YS1), (xb, -E), at=0.5)
    ray(c, (xb, -E), (xb, YSC), at=0.6)
    c.label(b + (0.04, 0.04), r"\mathrm{BS}", pos="right", gap=2)
    c.label((XM2, 0.42), "M_2", pos="above left", gap=2)
    c.label((K + 0.42, YM1), "M_1", pos="right", gap=4)
