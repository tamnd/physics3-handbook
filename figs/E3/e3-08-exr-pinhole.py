"""E3, Chapter 8, exr:coh-sun-pinhole, fig:coh-exr-pinhole. Young's experiment with sunlight, not to scale (the hole,
the spacing of the slits and the spread of the cone are drawn far larger than the numbers of the exercise allow).

Sunlight comes from the left onto a card with a round hole of width a. A narrow cone of light spreads from the hole to
two slits a distance d apart, at the distance L behind the card; light from each slit spreads on to a screen, and a
strip of grey beside the screen shows the fringes, I proportional to cos^2(pi y / s) with a drawn spacing s.
"""

import math

import numpy as np

from _e3_07 import W, grey, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

HA = 0.13                   # half the drawn hole
XS, HD, WS = 2.4, 0.3, 0.04  # the slits: their plane, half their spacing, half the width of a slit
HC = 0.5                    # half the height of the cone at the slits
XSC = 3.7                   # the screen
YH = 1.0                    # half the height of the card, the slits and the screen
SP = 0.32                   # the drawn spacing of the fringes
NFR = 120

ALT = ("A sketch, not to scale. Parallel arrows of sunlight come from the left onto a card with a small round hole of "
       "width a. A narrow cone of light spreads from the hole to the right, to a second card with two slits a "
       "distance d apart, at the distance L behind the first. Thin lines spread from each slit to a screen on the "
       "right, beside which a strip of light and dark bands shows the fringes.")


def wall(c, x, cuts):
    """A card at x from -YH to YH, open between the pairs of heights in cuts."""
    ys = [-YH] + [y for pair in cuts for y in pair] + [YH]
    for k in range(0, len(ys), 2):
        c.segment((x, ys[k]), (x, ys[k + 1]), color="ink", width=1.6)


@figure("e3-08-exr-pinhole", size=(W(0.75), 2.1), alt=ALT)
def exr_pinhole(c):
    # the cone from the hole to the slits
    cone = [(0.0, -HA), (XS, -HC), (XS, HC), (0.0, HA)]
    c.region(cone, color="accent", k=0.85)
    c.segment((0.0, HA), (XS, HC), color="accent", width=style.CTRL)
    c.segment((0.0, -HA), (XS, -HC), color="accent", width=style.CTRL)
    wall(c, 0.0, [(-HA, HA)])
    wall(c, XS, [(-HD - WS, -HD + WS), (HD - WS, HD + WS)])
    for y in (-0.75, -0.4, 0.4, 0.75):
        ray(c, (-1.3, y), (0.0, y), at=0.55, width=style.VECTOR)
    # light from the slits to the screen
    for ys in (-HD, HD):
        for yt in (-0.85, -0.3, 0.3, 0.85):
            c.segment((XS, ys), (XSC, yt), color="muted", width=style.CONSTR)
    c.segment((XSC, -YH), (XSC, YH), color="ink", width=1.6)
    edges = np.linspace(-0.9, 0.9, NFR + 1)
    for y0, y1 in zip(edges[:-1], edges[1:]):
        v = math.cos(math.pi * 0.5 * (y0 + y1) / SP) ** 2
        c.path([(XSC + 0.06, y0), (XSC + 0.2, y0), (XSC + 0.2, y1 + 0.003), (XSC + 0.06, y1 + 0.003)], color=None,
               fill=grey(v), closed=True)
    c.polygon([(XSC + 0.06, -0.9), (XSC + 0.2, -0.9), (XSC + 0.2, 0.9), (XSC + 0.06, 0.9)], color="ink",
              width=style.CONSTR)
    ph.dimension(c, (0.0, -HA), (0.0, HA), "a", offset=0.3)
    ph.dimension(c, (XS, -HD), (XS, HD), "d", offset=-0.3)
    ph.dimension(c, (0.0, -YH), (XS, -YH), "L", offset=-0.2)
    c.text((-0.75, 0.75), "sunlight", pos="above", gap=4)
    c.text((0.0, YH), "card", pos="above", gap=3)
    c.text((XS, YH), "slits", pos="above", gap=3)
    c.text((XSC + 0.1, YH), "screen", pos="above", gap=3)
