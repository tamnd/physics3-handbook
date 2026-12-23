"""A1, Chapter 7, fig:str-lab-pinhole. The live option of the lab: a long box with a pinhole in foil at the end that
points to the Sun and a white card at the other end. The reader stands with the back to the Sun, the box over a
shoulder, and looks only at the image on the card, through a window cut in the side. Inset: the image, 9.3 mm across
for a box of 1 m (the Sun is 0.533 degree across, 2 x 959.2 arcsec at 1 au), with spots as dark marks. The warning is
part of the figure. Not to scale.

The program checks the size of the image: 1 m x 2 tan(0.2665 degree) = 9.3 mm, and 18.6 mm for 2 m.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib.physics import ground, person

ANG = 2 * 959.2 / 3600                              # degrees, the angle of the Sun at 1 au
D1 = 1000 * 2 * math.tan(math.radians(ANG / 2))     # mm, the image for a box of 1 m
assert abs(D1 - 9.3) < 0.05 and abs(2 * D1 - 18.6) < 0.1

ALT = ("A drawing of a person standing outdoors with their back to the Sun, which is low in the sky behind them. A "
       "long narrow box rests on their shoulder and points back at the Sun. The far end of the box, towards the "
       "Sun, is covered with foil that has a pinhole; the near end, in front of the person, holds a white card. The "
       "person looks at the card through a window in the side of the box. An enlarged circle beside the box shows "
       "the image on the card: a pale disk 9 millimetres across with two small dark spots. A framed warning says: "
       "never look at the Sun; look only at the card.")


@figure("a1-07-lab-pinhole", size=(WIDE, 2.3), alt=ALT)
def pinhole(c):
    c.view(-0.4, 4.6, -0.25, 2.45)
    ground(c, -0.3, 4.5, 0.0)
    u = np.array([-math.cos(math.radians(30)), math.sin(math.radians(30))])    # towards the Sun
    n = np.array([-u[1], u[0]])
    sun = np.array([0.15, 2.1])
    c.circle(sun, 0.2, color="accent", width=style.VECTOR, fill=tint("accent", 0.6))
    c.text(sun + (0.25, 0.0), "Sun", pos="right")
    person(c, (2.7, 0.0), h=1.55, arm=-70.0, lean=0.18)
    low = np.array([3.15, 0.99])                      # the card end of the box, in front of the face
    high = low + 1.25 * u                             # the pinhole end, 1 m away in the drawing
    w = 0.09
    c.polygon([low + w * n, high + w * n, high - w * n, low - w * n], fill=tint("ink", 0.9), color="ink",
              width=style.VECTOR)
    c.segment(high + w * n, high - w * n, color="accent", width=style.CURVE)
    c.text(high + w * n, "foil, pinhole", pos="below left", gap=3)
    c.segment(low + w * n, low - w * n, color="ink", width=style.CURVE)
    c.segment(sun - 0.2 * u, high, color="accent", width=style.CONSTR, dash="dashed")
    c.text(low - w * n, "card", pos="above right", gap=2)
    c.text(high + 0.3 * (low - high) - 0.2 * n, "1 m", pos="above", gap=1)
    # the inset: the image on the card
    ic = np.array([4.1, 1.0])
    c.circle(ic, 0.33, color="muted", width=style.CONSTR, fill="white")
    c.circle(ic, 0.25, color="ink", width=style.VECTOR, fill=tint("ink", 0.85))
    c.point(ic + (0.08, -0.07), r=1.4)
    c.point(ic + (-0.1, 0.06), r=1.1)
    c.segment(low + (0.06, 0.0), ic - (0.33, 0.0), color="muted", width=style.CONSTR)
    c.text(ic - (0, 0.35), "image, 9 mm", pos="below", gap=1)
    c.rounded_rect(1.85, 1.9, 4.2, 2.42, 0.05, color="accent", width=style.VECTOR, fill="white")
    c.text((3.025, 2.27), "Never look at the Sun.", pos="center", color="accent")
    c.text((3.025, 2.05), "Look only at the card.", pos="center", color="accent")
