"""E1, Chapter 9, fig:mmt-opening. Two responses to one magnet. (a) Seen from above: a drinking straw balanced on a
pin, with a grape on each end. A stack of four neodymium discs is brought beside one grape, and the grape moves away
from it; the dashed straw is the position a moment later. (b) Seen from the side: the same stack holds an iron nail.
The drawing is to scale in centimetres: discs of 1.0 cm diameter, a straw of 18 cm, grapes of 2.2 cm."""

import math

import numpy as np
from _e1_09 import magnet_h, magnet

from phb.figlib import FULL, figure, style, tint

L = 9.0          # half the straw, cm
RG = 1.1         # radius of a grape, cm
TURN = math.radians(14)   # the turn of the straw that the dashed copy shows

ALT = ("(a) A top view of a drinking straw balanced on a pin, with a grape on each end. A short stack of magnets is "
       "held beside the right grape, and an arrow shows that the grape moves away from the magnets. A dashed copy of "
       "the straw shows it turned by a small angle. (b) A side view of the same stack of magnets holding an iron "
       "nail that hangs below it.")


def grape(c, p, dashed=False):
    c.circle(p, RG, color="ink", width=style.CTRL, fill=None if dashed else tint("muted", 0.75),
             dash="dashed" if dashed else "solid", layer=2)


@figure("e1-09-opening", size=(FULL, 2.3), panels=2, ratios=(2.3, 1), share=True, alt=ALT)
def opening(a, b):
    a.view(-11.5, 12.5, -4.5, 6.2)
    # the straw turned a little (dashed), then the straw at the start
    u = np.array([math.cos(TURN), math.sin(TURN)])
    a.path([-L * u, L * u], color="muted", width=style.CTRL, dash="dashed")
    grape(a, L * u, dashed=True)
    grape(a, -L * u, dashed=True)
    a.path([(-L, -0.25), (L, -0.25), (L, 0.25), (-L, 0.25)], color="ink", width=style.CTRL, closed=True,
           fill="white", layer=2)
    grape(a, (L, 0))
    grape(a, (-L, 0))
    a.point((0, 0), color="ink", r=1.8)
    a.text((0, -0.5), "pin", pos="below", color="mutedtext")
    a.text((-4.5, 0.3), "straw", pos="above", color="mutedtext")
    a.text((-L, RG + 0.2), "grape", pos="above", color="mutedtext")
    # the magnet stack below the right grape, its north face toward the grape
    magnet(a, L - 0.5, -RG - 2.4, L + 0.5, -RG - 0.4, north_up=True, labels=False)
    for k in range(1, 4):
        y = -RG - 2.4 + 0.5 * k
        a.segment((L - 0.5, y), (L + 0.5, y), color="ink", width=style.GRID, layer=3)
    a.text((L + 0.8, -RG - 1.4), "4 magnets", pos="right", color="mutedtext")
    a.arrow((L + 1.6, 0.4), (L + 1.6, 2.6), color="accent", width=style.VECTOR)
    a.text((L + 1.9, 1.6), "moves away", pos="right", color="accent")
    a.caption = "seen from above"

    b.view(-3.0, 3.0, -4.5, 6.2)
    magnet(b, -0.5, 3.2, 0.5, 5.2, north_up=False, labels=False)
    for k in range(1, 4):
        y = 3.2 + 0.5 * k
        b.segment((-0.5, y), (0.5, y), color="ink", width=style.GRID, layer=3)
    # the nail hangs from the bottom face: head 0.9 cm wide, shank 6 cm
    b.path([(-0.45, 3.2), (0.45, 3.2), (0.45, 2.95), (-0.45, 2.95)], color="ink", width=style.CTRL, closed=True,
           fill=tint("muted", 0.4), layer=2)
    b.path([(-0.13, 2.95), (0.13, 2.95), (0.13, -2.6), (0, -3.1), (-0.13, -2.6)], color="ink", width=style.CTRL,
           closed=True, fill=tint("muted", 0.4), layer=2)
    b.text((0.7, 4.2), "magnets", pos="right", color="mutedtext")
    b.text((0.4, 0.0), "iron nail", pos="right", color="mutedtext")
    b.caption = "seen from the side"
