"""E3, Chapter 8, fig:coh-predict. A question to answer before reading on: a white LED in a Michelson interferometer,
seen from above, not to scale (the plan of e3-07-michelson, without the compensator).

The light of the LED meets the beam splitter BS, a glass plate at 45 degrees; half goes up to the mirror M1, half on
to the mirror M2, and both come back through BS down to a card.

(a) No filter. The card, seen face on as a strip, shows the fringes of the LED near equal paths: the path difference
runs from -1.5 to 1.5 um across the strip (as if one mirror were tilted a little), and each point has the colour of
the LED light at that path difference (led_fringe_rgb of _e3_08, the LED spectrum times (1 + cos(2 pi x / lambda))/2,
white balanced to the LED): a white centre, a few coloured fringes on each side, and grey at the ends.

(b) The same, with a green filter, 10 nm wide at 530 nm, held in front of the LED. The card is left blank with a
"?": the reader is asked to predict the fringes, so the answer is not drawn.
"""

import math

import numpy as np

from _e3_02 import glass
from _e3_06 import lamp
from _e3_07 import W, hexcol, ray
from _e3_08 import led_fringe_rgb
from phb.figlib import figure, style
from phb.figlib import physics as ph

XL = -2.3                   # the LED
XF = -1.45                  # the filter
XM2, YM1 = 1.05, 1.05       # the mirrors
YC = -1.0                   # the top of the card
CW, CH = 0.62, 0.34         # half the width and the height of the card
HP, TP = 0.36, 0.08         # half the length and the thickness of BS
XMAX = 1500.0               # nm, the path difference at the ends of the strip
NSL = 240
GREEN = "#6CC070"           # the drawn colour of the filter

TAN = np.array([1.0, 1.0]) / math.sqrt(2)
NRM = np.array([1.0, -1.0]) / math.sqrt(2)
assert hexcol(led_fringe_rgb(0.0)) == "#FFFFFF"

ALT = ("Two panels, seen from above, not to scale. (a) A white LED on the left shines on a beam splitter, a glass "
       "plate at 45 degrees. Half of the light goes up to the mirror M1 and back, half goes on to the mirror M2 and "
       "back, and both beams come down to a card. The card shows a strip of fringes: a white centre with a few "
       "coloured fringes on each side, fading to grey. (b) The same, with a green filter, 10 nanometres wide, held "
       "in front of the LED. The card is left blank, with a question mark.")


def setup(c, filt):
    a0, b0 = -HP * TAN, HP * TAN
    h = TP / 2 * NRM
    pts = [a0 - h, b0 - h, b0 + h, a0 + h]
    glass(c, pts, k=0.7)
    c.polygon(pts, color="ink", width=style.CTRL)
    ph.surface(c, (XM2, -0.4), (XM2, 0.4))
    ph.surface(c, (0.4, YM1), (-0.4, YM1))
    lamp(c, (XL, 0.0), s=0.15, up=(-1.0, 0.0))
    ray(c, (XL + 0.17, 0.0), (0.0, 0.0), at=0.3 if filt else 0.55)
    ray(c, (0.0, 0.0), (XM2, 0.0), at=0.6)
    ray(c, (0.0, 0.0), (0.0, YM1), at=0.6)
    ray(c, (0.0, 0.0), (0.0, YC), at=0.6)
    if filt:
        c.path([(XF - 0.05, -0.3), (XF + 0.05, -0.3), (XF + 0.05, 0.3), (XF - 0.05, 0.3)], color="ink",
               width=style.CTRL, fill=GREEN, closed=True)
        c.text((XF, 0.3), "green filter, 10 nm", pos="above", gap=3)
    card = [(-CW, YC - CH), (CW, YC - CH), (CW, YC), (-CW, YC)]
    c.polygon(card, color="ink", width=style.CONSTR)
    c.text((-CW, YC - CH / 2), "card", pos="left", gap=3)
    c.text((XL, -0.15), "white LED", pos="below", gap=3)
    c.label(HP * TAN + (0.04, 0.04), r"\mathrm{BS}", pos="right", gap=2)
    c.label((XM2, 0.4), "M_2", pos="above", gap=3)
    c.label((0.4, YM1), "M_1", pos="right", gap=4)


@figure("e3-08-predict", size=(W(0.75), 2.05), panels=2, share=True, alt=ALT)
def predict(a, b):
    edges = np.linspace(-CW, CW, NSL + 1)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        x = XMAX * 0.5 * (e0 + e1) / CW
        right = min(CW, e1 + 0.003)
        a.path([(e0, YC - CH), (right, YC - CH), (right, YC), (e0, YC)], color=None,
               fill=hexcol(led_fringe_rgb(x)), closed=True)
    setup(a, False)
    a.caption = "no filter"
    setup(b, True)
    b.label((0.0, YC - CH / 2), "?", pos="center", gap=0, math=False)
    b.caption = "with a green filter"
