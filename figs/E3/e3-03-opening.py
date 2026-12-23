"""E3, Chapter 3, fig:lns-opening (ex:lns-phone). A phone camera, not to scale.

The phone of the text: f = 4.25 mm, a person 1.75 m tall at s_o = 3.0 m, the image at s_i = 4.26 mm behind the lens
and 2.48 mm tall, upside down (asserted in _e3_03). The drawing shortens the distance to the person (the break mark
on the axis) and draws the lens and the sensor much larger: in the units of the drawing the person stands at
s_o = 4.2 in front of a lens with f = 1.26, so the image is at s_i = 1.8 (thin_image) with m = -0.43. The rays from
the head and from the feet go to the top, the centre and the bottom of the lens and meet at the image points.
"""

import numpy as np

from _e3_03 import PHONE_H, PHONE_M, PHONE_SI, PHONE_SO, W, axis, lens, magnification, ray, thin_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

assert round(PHONE_SO / 1000, 1) == 3.0 and round(PHONE_SI, 2) == 4.26 and round(abs(PHONE_H * PHONE_M), 1) == 2.5

SO, SI = 4.2, 1.8
F = 1 / (1 / SO + 1 / SI)
assert abs(thin_image(SO, F) - SI) < 1e-12
M = magnification(SO, SI)
XL, XS = SO, SO + SI
HP = 1.8                                  # the height of the drawn person
Y_HEAD = 0.455 * HP                       # the centre of the head (ph.person) above the axis
Y_FEET = -Y_HEAD                          # the feet below the axis
HALF = 0.55                               # the half-height of the lens
FEET = "muted"                            # the second family of rays (the library forbids accent with series)

ALT = ("A phone camera, not to scale. A person stands on the left, 3.0 metres from the phone; a break mark on the "
       "axis shows that the distance is shortened. Rays from the head of the person go to the top, the centre and "
       "the bottom of the small lens of the phone. Behind the lens they meet at one point low on the sensor, "
       "4.26 millimetres behind the lens. Rays from the feet meet at one point high on the sensor. So the image on "
       "the sensor is upside down.")


def phone(c, x0, x1, y0, y1, gap, r=0.22):
    """The outline of the phone body, open at the lens in its left wall."""
    pts = [(x0, gap)]
    for cx, cy, a0 in ((x0 + r, y1 - r, 180), (x1 - r, y1 - r, 90), (x1 - r, y0 + r, 0), (x0 + r, y0 + r, 270)):
        for t in np.radians(np.linspace(a0, a0 - 90, 7)):
            pts.append((cx + r * np.cos(t), cy + r * np.sin(t)))
    pts.append((x0, -gap))
    c.polyline(pts, color="muted", width=style.VECTOR)


@figure("e3-03-opening", size=(W(1.0), 2.3), alt=ALT)
def opening(c):
    c.view(-0.6, 6.8, -1.85, 1.35)
    xb = 0.95
    axis(c, -0.4, xb - 0.08)
    axis(c, xb + 0.08, XS + 0.45)
    for x in (xb - 0.08, xb + 0.08):
        c.segment((x - 0.05, -0.13), (x + 0.05, 0.13), color="ink", width=style.CTRL)
    phone(c, XL - 0.08, XS + 0.5, -1.15, 1.15, HALF + 0.06)
    lens(c, XL, HALF)
    c.polygon([(XS - 0.05, -0.8), (XS + 0.05, -0.8), (XS + 0.05, 0.8), (XS - 0.05, 0.8)], fill="light",
              color="ink", width=style.CTRL)
    for y0, colour in ((Y_HEAD, "accent"), (Y_FEET, FEET)):
        img = np.array([XS, M * y0])
        for y in (HALF * 0.92, 0.0, -HALF * 0.92):
            ray(c, (0.0, y0), (XL, y), color=colour, width=style.VECTOR, at=0.62)
            ray(c, (XL, y), img, color=colour, width=style.VECTOR, arrow=False)
    c.arrow((XS, M * Y_FEET), (XS, M * Y_HEAD), color="ink", width=style.CURVE)
    ph.person(c, (0.0, Y_FEET), h=HP, arm=-80)
    c.text((XL - 0.12, HALF + 0.04), "lens", pos="above left")
    c.text((XS, -0.8), "sensor", pos="below")
    c.text((2.2, 1.15), "not to scale", pos="center")
    ph.dimension(c, (XL, -1.45), (0.0, -1.45), r"3.0\ \mathrm{m}")
    ph.dimension(c, (XS, -1.45), (XL, -1.45), r"4.26\ \mathrm{mm}")
