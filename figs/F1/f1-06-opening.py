"""F1, Chapter 6, fig:smy-opening. A container ship and its model in a towing tank, drawn to the same length on the
page. The model moves at the speed that gives the same Froude number, so the waves along the two hulls have the same
shape: the wavelength is 2 pi Fr L in each, with three crests along the hull. Not to scale between the two rows.
"""

import math

from phb.figlib import FULL, figure, tint

from _f1_06 import SHIP_L, SHIP_V, froude

X0, LEN = 0.55, 3.9                     # the stern and the length of the hull on the page
WAVE = 2 * math.pi * froude(SHIP_V, SHIP_L) * LEN        # the wavelength on the page
HULL = [(0.0, 0.0), (0.93, 0.0), (1.0, 0.1), (0.985, 0.2), (0.0, 0.2)]

ALT = ("Two rows. In the upper row a long container ship, marked ship, moves to the right on the sea. A double arrow "
       "under it is marked L and an arrow ahead of it is marked v. The water line along the hull rises and falls in "
       "a wave, with a crest at the bow and two more crests along the hull. In the lower row a model of the same "
       "shape, drawn to the same length, moves to the right in a long tank of water, held by a rod from a carriage "
       "on rails above the tank. It is marked model, with L m under it and v m ahead of it. The wave along the "
       "model has the same shape as the wave along the ship.")


def surface(x):
    """The height of the water at x on the page: flat ahead of the bow, a wave from the bow back."""
    xb = X0 + LEN
    if x > xb + 0.05:
        return 0.0
    d = xb + 0.05 - x
    return 0.06 * math.exp(-d / 6) * math.cos(2 * math.pi * d / WAVE) * min(1.0, d / 0.05)


def row(c, y, name, length, speed, tank):
    xs = [0.1 + 0.02 * k for k in range(int((5.0 - 0.1) / 0.02) + 1)]
    water = [(x, y + surface(x)) for x in xs]
    c.region(water + [(5.0, y - 0.3), (0.1, y - 0.3)], color="accent", k=0.85)
    c.path(water, color="accent", width=0.8)
    c.path([(X0 + LEN * a, y - 0.12 + LEN * b) for a, b in HULL], color="ink", width=0.8, closed=True, fill="white")
    for k in range(9):
        x = X0 + 0.35 + 0.33 * k
        c.path([(x, y + 0.66), (x + 0.28, y + 0.66), (x + 0.28, y + 0.78), (x, y + 0.78)], color="ink", width=0.5,
               closed=True, fill=tint("ink", 0.85))
    c.path([(X0 + 0.05, y + 0.66), (X0 + 0.05, y + 0.95), (X0 + 0.3, y + 0.95), (X0 + 0.3, y + 0.66)], color="ink",
           width=0.6)
    c.text((X0 + LEN / 2, y + 0.78), name, pos="above", gap=4)
    c.arrow((X0 + LEN + 0.15, y + 0.3), (X0 + LEN + 0.5, y + 0.3), width=0.8)
    c.label((X0 + LEN + 0.5, y + 0.3), speed, pos="right", gap=2)
    c.arrow((X0, y - 0.22), (X0 + LEN, y - 0.22), both=True, width=0.5)
    c.label((X0 + LEN / 2, y - 0.22), length, pos="below", gap=2)
    if tank:
        c.path([(0.1, y + 1.35), (5.0, y + 1.35)], color="ink", width=0.8)
        c.rounded_rect(X0 + 2.6, y + 1.1, X0 + 3.5, y + 1.35, 0.04, color="ink", width=0.7, fill="white")
        c.path([(X0 + 3.05, y + 1.1), (X0 + 3.05, y + 0.78)], color="ink", width=1.0)
        c.text((X0 + 2.6, y + 1.22), "carriage", pos="left", gap=4)


@figure("f1-06-opening", size=(FULL, 3.5), alt=ALT)
def opening(c):
    row(c, 2.45, "ship", "L", "v", False)
    row(c, 0.3, "model", r"L_\text{m}", r"v_\text{m}", True)
