"""A1, Chapter 2, fig:ems-pinhole. The pinhole image of the Sun (eq:ems-pinhole): the rays from the top and the bottom
of the Sun cross at the hole and make an image of diameter d on a card at the distance x, upside down. The two
triangles, Sun and hole, hole and image, have the same angle theta at the hole, so d/x = D/d_sun. A hole of size a
spreads each point of the Sun into a spot about a wide, which blurs the two edges of the image and adds about a to d.

Not to scale: the drawing has the Sun 5 units from the hole and 1.8 units across (theta = 20.4 degrees instead of
0.53), the card 2.6 units behind the hole, and an exaggerated hole. The program checks that the image is d = x D/d_sun
and that the rays from one point of the Sun through the two edges of the hole spread over about a on the card.
"""

import math

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

import _a1_02 as k

DS, RS = 5.0, 0.9                       # the drawn distance and radius of the Sun
X = 2.6                                 # the drawn distance of the card
A = 0.2                                 # the drawn size of the hole
D_IMG = X * 2 * RS / DS                 # the image by similar triangles
SPOT = A * (1 + X / DS)                 # the spot of one point of the Sun through the hole
assert abs(D_IMG / X - 2 * RS / DS) < 1e-12 and abs(SPOT - A) < 0.6 * A
THETA = math.degrees(2 * math.atan(RS / DS))
assert abs(THETA - 20.4) < 0.05

ALT = ("A side view, not to scale. On the left is the Sun, of diameter D sub Sun, at the distance d sub Sun from a "
       "small hole in a sheet of foil. A ray from the top of the Sun and a ray from the bottom cross at the hole and "
       "go on to a card at the distance x behind it, where they mark the ends of an image of diameter d, upside down. "
       "The two triangles, from the Sun to the hole and from the hole to the image, share the angle theta sub Sun at "
       "the hole. The hole has the size a, and the edges of the image are blurred over about a.")


@figure("a1-02-pinhole", size=(WIDE, 2.3), alt=ALT)
def pinhole(c):
    top, bot = (-DS, RS), (-DS, -RS)
    h = D_IMG / 2
    # the two triangles
    c.region([top, (0, 0), bot], color="accent", k=0.88)
    c.region([(0, 0), (X, -h), (X, h)], color="accent", k=0.88)
    k.sun(c, (-DS, 0), r=RS, ray=0.16)
    c.text((-DS, RS + 0.2), "Sun", pos="above", gap=2)
    # the rays through the middle of the hole, the top of the Sun to the bottom of the image
    c.path([top, (X, -h)], color="accent", width=0.9)
    c.path([bot, (X, h)], color="accent", width=0.9)
    # the rays from the top of the Sun through the two edges of the hole: a spot about a wide
    for e in (1, -1):
        y_card = e * A / 2 + (e * A / 2 - RS) * X / DS
        c.path([top, (0, e * A / 2), (X, y_card)], color="accent", width=0.35, dash="dotted")
    # the foil with the hole
    c.path([(0, A / 2), (0, 1.15)], color="ink", width=2.0)
    c.path([(0, -A / 2), (0, -1.15)], color="ink", width=2.0)
    c.text((0, 1.15), "foil", pos="above", gap=2)
    c.path([(0.28, 0.62), (0.03, A / 2 + 0.02)], color="muted", width=0.4)
    c.label((0.28, 0.62), "a", pos="above right", gap=1)
    # the angles at the hole
    c.angle((0, 0), top, bot, r=40)
    c.label((-1.25, 0), r"\theta_\odot", pos="center", halo=True)
    c.angle((0, 0), (X, -h), (X, h), r=40)
    c.label((1.25, 0), r"\theta_\odot", pos="center", halo=True)
    # the card and the image, with its blurred edges
    c.path([(X + 0.04, -1.0), (X + 0.04, 1.0)], color="ink", width=1.4)
    c.text((X + 0.04, 1.0), "card", pos="above", gap=2)
    c.path([(X - 0.03, -h + SPOT / 2), (X - 0.03, h - SPOT / 2)], color="accent", width=3.0)
    for s in (1, -1):
        c.path([(X - 0.03, s * (h - SPOT / 2)), (X - 0.03, s * (h + SPOT / 2))], color=tint("accent", 0.6), width=3.0)
    # the lengths
    ph.dimension(c, bot, top, r"D_\odot", offset=1.35)
    ph.dimension(c, (X, -h), (X, h), "d", offset=-0.5)
    ph.dimension(c, (-DS, -1.25), (0, -1.25), r"d_\odot", offset=-0.25)
    ph.dimension(c, (0, -1.25), (X, -1.25), "x", offset=-0.25)
    k.not_to_scale(c, (-DS - 1.7, -1.85), pos="right")
    c.view(-DS - 1.75, X + 1.3, -2.05, 1.6)
