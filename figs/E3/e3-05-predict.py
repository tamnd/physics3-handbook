"""E3, Chapter 5, fig:pol-predict (the Predict question). A clear rhomb of calcite, 10 mm on a side, lies on a page with
one black dot under it, seen from above. The top face is a rhombus with the angles 101.9 and 78.1 degrees of a
cleavage face of calcite; the bottom face, seen through the clear crystal, is the same rhombus moved along the short
diagonal, a stylized thickness. (a) The dot shows twice, the two images 1 mm apart (one tenth of the side, asserted)
along the short diagonal of the face. (b) The same crystal turned by 90 degrees on the page, with the dots left out:
the question asks what the reader will see.
"""

import math

import numpy as np

from _e3_05 import W, unit
from phb.figlib import figure, style

SIDE = 10.0                                   # mm
ACUTE = 78.08                                 # degrees, the acute angle of a face of the rhomb
HALF_LONG = SIDE * math.cos(math.radians(ACUTE / 2))
HALF_SHORT = SIDE * math.sin(math.radians(ACUTE / 2))
assert abs(math.hypot(HALF_LONG, HALF_SHORT) - SIDE) < 1e-12 and HALF_SHORT < HALF_LONG
SPLIT = 1.0                                   # mm between the two images
assert abs(SPLIT / SIDE - 0.1) < 1e-12
THICK = np.array([0.0, -2.2])                 # the bottom face, along the short diagonal (stylized)

ALT = ("Two drawings of a clear rhomb of calcite on a page, seen from above, with its bottom edges seen through it. "
       "(a) Through the crystal one black dot on the page shows as two dots, about a tenth of the side of the "
       "crystal apart, along the short diagonal of the top face. (b) The same crystal turned by 90 degrees on the "
       "page; the dots are left out.")


def _rhomb(turn):
    """The top face: the long diagonal along x, the short one along y, turned by turn degrees."""
    pts = np.array([(HALF_LONG, 0), (0, HALF_SHORT), (-HALF_LONG, 0), (0, -HALF_SHORT)])
    u, v = unit(turn), unit(turn + 90)
    return pts[:, 0:1] * u + pts[:, 1:2] * v


def _crystal(c, turn):
    top = _rhomb(turn)
    th = THICK[1] * unit(turn + 90)
    bot = top + th
    c.polygon([(-13, -13), (13, -13), (13, 11), (-13, 11)], color=None, fill="muted!6")
    c.polygon(bot, color="muted", width=style.CTRL)
    for p in top:
        c.segment(p, p + th, color="muted", width=style.CTRL)
    c.polygon(top, color="ink", width=style.VECTOR, fill="white", opacity=0.55)
    return top


@figure("e3-05-predict", size=(W(0.75), 1.9), panels=2, alt=ALT)
def predict(a, b):
    _crystal(a, 0.0)
    for s in (-0.5, 0.5):
        a.point((0.0, s * SPLIT - 0.6), r=1.6, color="ink")    # small dots, so that the two images stand apart
    a.caption = "seen from above"
    _crystal(b, 90.0)
    b.caption = r"turned by $90^\circ$"
