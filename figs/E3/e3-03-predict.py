"""E3, Chapter 3, fig:lns-predict (index.md and ex:lns-half-lens). A lamp, a lens and a card with the image of the
lamp, upside down; a hand covers the top half of the lens. No rays are drawn, so that the figure does not give the
answer. In the units of the drawing the lamp is at s_o = 3.0 in front of a lens with f = 1.333, so the image is at
s_i = 2.4 (thin_image) with m = -0.8. The card is drawn turned a little, so that the image on it shows.
"""

import numpy as np

from _e3_03 import W, axis, lens, magnification, thin_image
from phb.figlib import figure, style

SO, F = 3.0, 4.0 / 3.0
SI = thin_image(SO, F)
M = magnification(SO, SI)
assert abs(SI - 2.4) < 1e-12 and abs(M + 0.8) < 1e-12
XL = SO
XC = SO + SI
HALF = 0.85
BULB_C, BULB_R = np.array([0.0, 0.12]), 0.36

ALT = ("A lamp with a round bulb stands on the left. A lens in the middle throws its image onto a white card on the "
       "right. The image on the card is upside down. A hand comes down from above and covers the top half of the "
       "lens. No rays are drawn.")


def bulb():
    """The outline of the bulb and of its base as lists of points (u, y) about the axis."""
    a = np.radians(np.linspace(-62, 242, 73))
    glass = [(BULB_C[0] + BULB_R * np.cos(t), BULB_C[1] + BULB_R * np.sin(t)) for t in a]
    base = [(-0.16, -0.2), (0.16, -0.2), (0.16, -0.46), (-0.16, -0.46)]
    return glass, base


def on_card(pts):
    """A point (u, y) of the lamp to its image on the card, drawn in the turned plane of the card."""
    out = []
    for u, y in pts:
        ui, yi = M * u, M * y
        out.append((XC + 0.55 * ui, yi + 0.28 * ui))
    return out


def card_pt(u, y):
    return (XC + 0.55 * u, y + 0.28 * u)


@figure("e3-03-predict", size=(W(0.75), 1.9), alt=ALT)
def predict(c):
    c.view(-0.8, 6.0, -1.3, 1.6)
    axis(c, -0.6, XC - 0.4)
    glass, base = bulb()
    c.region(glass, color="accent", k=0.8)
    c.polygon(glass, color="ink", width=style.VECTOR)
    c.polygon(base, fill="light", color="ink", width=style.VECTOR)
    for y in (-0.29, -0.37):
        c.segment((-0.16, y), (0.16, y), color="ink", width=style.CTRL)
    c.text((0.0, -0.46), "lamp", pos="below")
    lens(c, XL, HALF)
    c.text((XL, -HALF), "lens", pos="below")
    card = [card_pt(-0.75, -0.95), card_pt(0.75, -0.95), card_pt(0.75, 0.95), card_pt(-0.75, 0.95)]
    c.region(card, color="white", k=0.0)
    c.polygon(card, color="ink", width=style.VECTOR)
    ig = on_card(glass)
    c.region(ig, color="accent", k=0.8)
    c.polygon(ig, color="ink", width=style.CTRL)
    c.polygon(on_card(base), fill="light", color="ink", width=style.CTRL)
    c.text((XC, card_pt(-0.75, -0.95)[1]), "card", pos="below")
    xs = XL - 0.3 + 0.15 * np.arange(4)
    for k, x in enumerate(xs):
        c.rounded_rect(x, -0.04 + 0.03 * abs(k - 1.3), x + 0.15, 0.7, 0.07, fill="light", color="ink",
                       width=style.VECTOR)
    c.rounded_rect(XL - 0.32, 0.5, XL + 0.32, 2.2, 0.12, fill="light", color="ink", width=style.VECTOR)
    c.text((XL + 0.32, 1.05), "hand", pos="right")
