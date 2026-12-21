"""A1, Chapter 2, fig:ems-exr-pinhole-moon. The pinhole image of the full Moon of exr:ems-pinhole-moon: the rays from
the two edges of the Moon cross in a hole of width a and make an image of width theta x + a on a card at the distance
x, not to scale.

The Moon is far, so the rays from one point of its edge that pass the hole are parallel: a band of width a. The band
from the top edge goes down at theta/2 below the axis and the band from the bottom edge up at theta/2 above it; on
the card their middles are theta x apart and their outer edges theta x + a apart. The drawing exaggerates theta (18
degrees instead of 0.518) and a, and shortens the distance of the Moon; it gives no numbers, since the exercise asks
for them.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

import _a1_02 as k

HALF = math.radians(9.0)               # half the drawn angular size of the Moon
A = 0.22                               # the drawn width of the hole
X = 3.0                                # the drawn distance of the card
LM = 4.6                               # the drawn distance of the Moon
RM = LM * math.tan(HALF)               # its drawn radius, so that it covers 2 HALF from the hole
T = math.tan(HALF)
TOP, BOT = X * T + A / 2, -(X * T + A / 2)
assert abs((TOP - BOT) - (2 * X * T + A)) < 1e-12          # the image is theta x + a wide

ALT = ("A side view, not to scale. On the left is the full Moon. Two narrow bands of rays, one from its top edge and "
       "one from its bottom edge, cross in a small hole of width a in a sheet and go on to a card at the distance x "
       "behind the hole. Each band is as wide as the hole. The angle theta between the two bands is the angular size "
       "of the Moon. On the card the middles of the two bands are theta x apart, and the whole image is theta x plus "
       "a wide.")


def band(c, sign):
    """The band of rays from one edge of the Moon (sign +1: the top edge, going down), from the Moon to the card."""
    x0 = -LM + 0.15
    def y(x, e):
        return -sign * T * x + e * A / 2
    c.path([(x0, y(x0, 1)), (X, y(X, 1)), (X, y(X, -1)), (x0, y(x0, -1))], color=None, closed=True,
           fill=tint("accent", 0.8))
    for e in (1, -1):
        c.path([(x0, y(x0, e)), (X, y(X, e))], color="accent", width=0.6)


@figure("a1-02-exr-pinhole-moon", size=(WIDE, 2.1), alt=ALT)
def exr_pinhole_moon(c):
    # the axis, with a break: the Moon is much farther than drawn
    c.path([(-LM, 0), (X + 0.1, 0)], color="muted", width=0.4, dash="dashdotted")
    for dx in (-0.06, 0.06):
        c.path([(-2.6 + dx - 0.07, -0.13), (-2.6 + dx + 0.07, 0.13)], color="ink", width=0.6)
    band(c, +1)
    band(c, -1)
    k.moon_face(c, (-LM, 0.0), RM, 0.0)
    c.text((-LM, -RM), "Moon", pos="below", gap=3)
    # the sheet with the hole
    c.path([(0, A / 2), (0, 1.05)], color="ink", width=2.0)
    c.path([(0, -A / 2), (0, -1.05)], color="ink", width=2.0)
    c.text((0, 1.05), "hole", pos="above", gap=2)
    # the angle at the hole between the middles of the two bands
    c.angle((0, 0), (-1, T), (-1, -T), r=34)
    c.label((-1.55, 0), r"\theta", pos="center", halo=True)
    # the width of the hole
    c.path([(-0.32, A / 2), (-0.06, A / 2)], color="muted", width=0.4)
    c.path([(-0.32, -A / 2), (-0.06, -A / 2)], color="muted", width=0.4)
    c.arrow((-0.25, 0.55), (-0.25, A / 2), color="muted", width=0.4)
    c.arrow((-0.25, -0.55), (-0.25, -A / 2), color="muted", width=0.4)
    c.label((-0.25, 0.55), "a", pos="above", gap=1.5)
    # the card and the image
    c.path([(X, TOP), (X, BOT)], color="accent", width=3.0)
    c.path([(X + 0.03, -0.95), (X + 0.03, 0.95)], color="ink", width=1.2)
    c.text((X + 0.03, 0.95), "card", pos="above", gap=2)
    ph.dimension(c, (X, -X * T), (X, X * T), r"\theta x", offset=-0.35)
    ph.dimension(c, (X, BOT), (X, TOP), r"\theta x + a", offset=-1.05)
    ph.dimension(c, (0, -1.05), (X, -1.05), "x", offset=-0.2)
    k.not_to_scale(c, (-2.3, -1.3), pos="center")
    c.view(-LM - RM - 0.1, X + 2.3, -1.6, 1.4)
