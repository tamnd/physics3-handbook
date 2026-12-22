"""A1, Chapter 2, fig:ems-predict. Two sticks 1.00 m tall at local noon on 20 March 2027, in Ho Chi Minh City and in
Hanoi, seen from the east (south on the left, north on the right), with the noon Sun to the south and the shadows
left for the reader to draw.

The distance, about 1130 km from north to south, is that of the text (the parallels are 1129 km apart on the GRS80
ellipsoid, @fig:ems-hanoi-hcmc). The figure gives no angle of the Sun and no shadow, since the Predict asks for them;
the two scenes are not to scale with the distance between them.
"""

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

STICK = 1.00
DX = 3.1           # the distance between the two scenes on the page, not to scale
LAT_HN, LAT_HC = k.PLACES["Hanoi"][0], k.PLACES["Ho Chi Minh City"][0]
assert LAT_HN > LAT_HC                     # Hanoi is the northern city: it goes on the right
assert abs((LAT_HN - LAT_HC) * 110.6 - 1130) < 5

ALT = ("A side view with south on the left and north on the right. On the left, a stick 1.00 metre tall stands "
       "upright on level ground in Ho Chi Minh City; on the right, the same stick stands in Hanoi, about 1130 "
       "kilometres to the north. The noon Sun is drawn high on the south side, to the left of both. A question mark "
       "on the north side of each stick marks the place of its shadow, which the reader is to draw. The distance "
       "between the cities is not to scale.")


def scene(c, x0, city):
    """A stick on level ground with its foot at (x0, 0), south on the left."""
    k.horizon(c, x0 - 0.75, x0 + 1.15, gap=0.12, depth=0.08)
    c.text((x0 - 0.75, 0.0), "S", pos="left", color="mutedtext", gap=2)
    c.text((x0 + 1.15, 0.0), "N", pos="right", color="mutedtext", gap=2)
    c.segment((x0, 0.0), (x0, STICK), color="ink", width=1.6)
    c.label((x0, STICK / 2), r"1.00\ \mathrm{m}", pos="left", gap=3)
    c.text((x0 + 0.5, 0.0), "?", pos="above", gap=3)
    c.text((x0 + 0.2, -0.12), city, pos="below", gap=2)


@figure("a1-02-predict", size=(WIDE, 2.0), alt=ALT)
def predict(c):
    scene(c, 0.0, "Ho Chi Minh City")
    scene(c, DX, "Hanoi")
    k.sun(c, (-0.75, 1.55), r=0.11, ray=0.07)
    c.text((-0.55, 1.55), "noon Sun, to the south", pos="right", gap=4)
    y = -0.72
    ph.dimension(c, (0.0, y), (DX, y), None, ext=False)
    c.text((DX / 2, y), "about 1130 km from south to north", pos="above", gap=2)
    k.not_to_scale(c, (DX / 2, y), pos="below")
