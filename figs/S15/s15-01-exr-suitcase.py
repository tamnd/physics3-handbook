"""S15, Chapter 1, fig:fan-exr-suitcase (exr:fan-suitcase). Nam walks to the right on a level carpet and drags a
suitcase of 18 kg, lying on its side, by a strap from its top front edge at 35 degrees above the level (SC_* of
_s15_01c.py): a dotted level line and the arc at the edge, and an open arrow for the velocity. The stick person is
placed so that his back hand lies on the line of the strap. No forces (the reader draws those).
"""

import math

import numpy as np

from _s15_01c import SC_M, SC_T, cosd, sind

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (SC_M, SC_T) == (18.0, 35.0)

ALT = ("A person walks to the right on a level carpet. Behind him a suitcase lies on its side on the carpet, marked "
       "18 kg. A strap runs from the top front edge of the suitcase up to the right, to the back hand of the person, "
       "at an angle marked 35 degrees above a dotted level line. A thin arrow above the suitcase points right, "
       "marked v.")

W, H = 0.8, 0.42               # the suitcase, its bottom on the carpet, centred at x = 0
PH, ARM, LEAN = 1.7, -112.0, 0.05


@figure("s15-01-exr-suitcase", size=(3.8, 1.85), alt=ALT)
def suitcase(c):
    ph.block(c, (0.0, H / 2), W, H, label=r"18\,\mathrm{kg}")
    edge = np.array([W / 2, H])
    e = np.array([cosd(SC_T), sind(SC_T)])
    # the hand of ph.person: shoulder at (x + LEAN, 0.73 PH), then 0.32 PH along ARM
    hy = 0.73 * PH + 0.32 * PH * math.sin(math.radians(ARM))
    t = (hy - edge[1]) / e[1]
    hand = edge + t * e
    x = hand[0] - LEAN - 0.32 * PH * math.cos(math.radians(ARM))
    got = ph.person(c, (x, 0.0), h=PH, arm=ARM, lean=LEAN)
    assert np.allclose(got, hand)
    ph.rope(c, [tuple(edge), tuple(hand)])
    c.path([tuple(edge), tuple(edge + (0.55, 0.0))], color="muted", width=style.CONSTR, dash="dotted")
    c.angle(tuple(edge), tuple(edge + (0.5, 0.0)), tuple(edge + 0.5 * e), r"35^\circ", r=22)
    c.arrow((-0.35, H + 0.28), (0.2, H + 0.28), color="ink", width=style.CTRL, label="v", pos="right")
    ph.ground(c, -0.7, x + 0.6, 0.0)
