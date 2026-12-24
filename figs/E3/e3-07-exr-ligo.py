"""E3, Chapter 7, exr:ifr-ligo. A detector of gravitational waves seen from above, not to scale: a laser, a beam
splitter BS, two arms of length L at a right angle with a mirror at each end, and a detector at the output. Small
arrows show the passing wave stretching one arm by hL/2 and squeezing the other by hL/2. The beams out and back are
drawn a little apart (by 2 E) so that both can be seen.
"""

import math

import numpy as np

from _e3_02 import glass
from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

E = 0.07
HP, TP = 0.3, 0.07
LA = 3.0                    # the drawn length of an arm
XL, YD = -1.0, -1.0         # the end of the laser and the top of the detector
TAN = np.array([1.0, 1.0]) / math.sqrt(2)
NRM = np.array([1.0, -1.0]) / math.sqrt(2)
K = TP / 2 * math.sqrt(2)

ALT = ("A sketch, not to scale, of a detector of gravitational waves seen from above. A laser on the left sends light "
       "to a beam splitter. Two arms of length L, at a right angle, run to the right and up, with a mirror at each "
       "end. The returning light goes down to a detector. A small arrow at the end of the right arm points outward, "
       "marked plus h L over 2: the wave stretches this arm. A small arrow at the end of the upper arm points inward, "
       "marked minus h L over 2: the wave squeezes it.")


@figure("e3-07-exr-ligo", size=(W(0.75), 2.7), alt=ALT)
def exr_ligo(c):
    a, b = -HP * TAN, HP * TAN
    h = TP / 2 * NRM
    pts = [a - h, b - h, b + h, a + h]
    glass(c, pts, k=0.7)
    c.polygon(pts, color="ink", width=style.CTRL)
    c.segment(a + h, b + h, color="ink", width=2.0)
    ph.surface(c, (LA, -0.35), (LA, 0.35))
    ph.surface(c, (K + 0.35, LA), (K - 0.35, LA))
    # the laser and the detector
    c.polygon([(XL - 0.75, E - 0.17), (XL, E - 0.17), (XL, E + 0.17), (XL - 0.75, E + 0.17)], color="ink",
              width=style.CTRL, fill="muted!45")
    c.text((XL - 0.375, E + 0.17), "laser", pos="above", gap=3)
    xb = -E + K
    c.polygon([(xb - 0.2, YD - 0.2), (xb + 0.2, YD - 0.2), (xb + 0.2, YD), (xb - 0.2, YD)], color="ink",
              width=style.CTRL, fill="ink")
    c.text((xb + 0.2, YD - 0.1), "detector", pos="right", gap=4)
    # the beams
    xo = E + K
    ray(c, (XL, E), (xo, E), at=0.35)
    ray(c, (xo, E), (LA, E), at=0.5)
    ray(c, (LA, -E), (xb, -E), at=0.5)
    ray(c, (xo, E), (xo, LA), at=0.5)
    ray(c, (xb, LA), (xb, -E), at=0.5)
    ray(c, (xb, -E), (xb, YD), at=0.85)
    # the lengths and the wave
    ph.dimension(c, (0.0, -0.1), (LA, -0.1), "L", offset=-0.35)
    ph.dimension(c, (-0.1, LA), (-0.1, E), "L", offset=-0.35)
    c.arrow((LA + 0.22, 0.5), (LA + 0.67, 0.5), width=style.VECTOR)
    c.label((LA + 0.45, 0.5), r"+hL/2", pos="above", gap=4)
    c.arrow((0.75, LA + 0.6), (0.75, LA + 0.15), width=style.VECTOR)
    c.label((0.75, LA + 0.4), r"-hL/2", pos="right", gap=4)
    c.label(b + (0.03, 0.03), r"\mathrm{BS}", pos="right", gap=2)
