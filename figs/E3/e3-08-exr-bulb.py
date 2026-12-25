"""E3, Chapter 8, exr:coh-bulb-distance, fig:coh-exr-bulb. A frosted bulb of width b at the distance R from two slits
a distance d apart, not to scale (the bulb, the spacing of the slits and the angle are drawn far larger than the
numbers of the exercise allow).

The bulb is a round source of diameter b, drawn as a circle on a small base. Dashed lines run from its top and bottom
edges to the midpoint of the slits; the angle between them is theta_s = b / R, the angle the bulb fills seen from the
slits. R runs from the centre of the bulb to the plane of the slits.
"""

import math

from _e3_06 import lamp
from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

RB = 0.7                    # the drawn radius of the bulb, b / 2
XS = 3.0                    # the plane of the slits, R
HD, WS = 0.22, 0.04         # half the spacing and half the width of a slit
YH = 1.0                    # half the height of the card of the slits
TH = 2 * math.degrees(math.atan(RB / XS))
assert 25 < TH < 30         # the drawn angle

ALT = ("A sketch, not to scale. A frosted bulb on the left, a round source of width b, faces a card with two slits a "
       "distance d apart at the distance R to the right. Dashed lines run from the top and the bottom edges of the "
       "bulb to the midpoint between the slits, where an arc marks the angle theta s between them, the angle that "
       "the bulb fills seen from the slits.")


@figure("e3-08-exr-bulb", size=(W(0.75), 2.0), alt=ALT)
def exr_bulb(c):
    lamp(c, (0.0, 0.0), s=RB, up=(1.0, 0.0), fill="muted!20")
    ys = [-YH, -HD - WS, -HD + WS, HD - WS, HD + WS, YH]
    for k in range(0, len(ys), 2):
        c.segment((XS, ys[k]), (XS, ys[k + 1]), color="ink", width=1.6)
    m = (XS, 0.0)
    for y in (RB, -RB):
        c.segment((0.0, y), m, color="ink", width=style.CTRL, dash="dashed")
    r = 1.3
    a = math.radians(TH / 2)
    c.arc(m, r, 180 - TH / 2, 180 + TH / 2, color="ink", width=style.CTRL)
    c.label((XS - r - 0.05, 0.0), r"\theta_\mathrm{s}", pos="left", gap=2)
    assert r * math.sin(a) > 0.25
    ph.dimension(c, (0.0, -RB), (0.0, RB), "b", offset=1.35)
    ph.dimension(c, (XS, -HD), (XS, HD), "d", offset=-0.3)
    ph.dimension(c, (0.0, -RB), (XS, -RB), "R", offset=-0.55)
    c.text((0.0, RB), "frosted bulb", pos="above", gap=4)
    c.text((XS, YH), "slits", pos="above", gap=3)
