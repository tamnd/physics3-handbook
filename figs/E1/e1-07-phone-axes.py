"""E1, Chapter 7, fig:mag-phone-axes. The axes of the sensor of a phone, and the parts of the field of the Earth.

(a) The phone seen from the front: x to the right along the screen, y up along the screen, z out of the screen (a
dot in a circle). (b) The field of the Earth at a place in the north half, seen from the east, so that north is to
the right: B points north and down at the dip angle delta below the horizontal, with the horizontal part H and the
downward part Z, tan delta = Z/H. The angle drawn is the dip at Hanoi, 31.9 degrees (data/E1/igrf-site).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_07 import outof

DIP = math.radians(31.86)
L = 1.9
Bv = L * np.array([math.cos(DIP), -math.sin(DIP)])
assert abs(math.degrees(math.atan2(-Bv[1], Bv[0])) - 31.86) < 1e-9

ALT = ("Two panels. The first shows a phone from the front, with three axes drawn from the middle of its screen: x "
       "to the right, y up toward the top of the phone, and z out of the screen, shown by a dot in a circle. The "
       "second is a side view, seen from the east, with a horizontal line. An arrow B points to the "
       "right, north, and down at the dip angle below the horizontal. Dashed lines show its horizontal part H toward "
       "the north and its downward part Z.")


@figure("e1-07-phone-axes", size=(FULL * 0.9, 2.4), panels=2, share=False, alt=ALT)
def phone_axes(a, b):
    a.rounded_rect(-0.65, -1.2, 0.65, 1.2, 0.15, color="ink", width=1.4)
    a.rounded_rect(-0.55, -1.0, 0.55, 1.0, 0.04, color="muted", width=style.CTRL)
    a.circle((0.3, 1.1), 0.03, color="ink", width=style.CTRL)
    a.arrow((0, 0), (0.95, 0), color="ink", width=1.2, label="x", pos="right")
    a.arrow((0, 0), (0, 1.5), color="ink", width=1.2, label="y", pos="above")
    outof(a, (0, 0), r=0.1, color="ink")
    a.label((-0.08, -0.08), "z", pos="below left")
    a.caption = "the axes of the sensor"

    b.segment((-0.3, 0.0), (2.6, 0.0), color="muted", width=style.CONSTR)
    o = np.array([0.2, 0.0])
    b.arrow(o, o + Bv, color="accent", width=1.4, label=r"\mathbf{B}", pos="below")
    b.segment(o, o + (Bv[0], 0), color="ink", width=style.CTRL, dash="dashed")
    b.segment(o + (Bv[0], 0), o + Bv, color="ink", width=style.CTRL, dash="dashed")
    b.label(o + (Bv[0] / 2, 0), "H", pos="above")
    b.label(o + (Bv[0], Bv[1] / 2), "Z", pos="right")
    b.angle(o, o + Bv, o + (1, 0), label=r"\delta", r=22)
    b.text((2.4, 0.35), "north", pos="center", size="footnotesize")
    b.text((-0.1, 0.35), "south", pos="center", size="footnotesize")
    b.caption = "the field, seen from the east"
