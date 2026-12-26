"""S15, Chapter 4, fig:cen-predict (the Predict of the opening). A cart at rest on the top of a first hill of a
coaster, and a later hill drawn dashed that rises above the first, with a question mark at its top. The hills are
half cosine waves as in _s15_04a.py, a first hill of 40 m and a later one of 48 m, S units of the drawing for each
metre, over hatched ground.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.035
H1, H2 = 40.0, 48.0


def wave(x0, h0, x1, h1, n=60):
    return [(S * (x0 + (x1 - x0) * i / n), S * (h0 + (h1 - h0) * (1 - math.cos(math.pi * i / n)) / 2))
            for i in range(n + 1)]


ALT = ("A first hill of a roller coaster on the left, with a small cart at rest on its top, marked at rest. The "
       "track drops to the ground and climbs again into a second hill, drawn dashed, whose top is higher than the "
       "first. A question mark stands above the top of the dashed hill.")


@figure("s15-04-predict", size=(3.0, 2.0), alt=ALT)
def predict(c):
    ph.ground(c, -18 * S, 72 * S, 0.0)
    c.path(wave(-16, 10, 0, H1) + wave(0, H1, 22, 0)[1:], color="ink", width=style.CURVE)
    c.path(wave(22, 0, 46, H2) + wave(46, H2, 70, 12)[1:], color="ink", width=style.CURVE, dash="dashed")
    ph.cart(c, (0.0, H1 * S), w=0.32, h=0.1, color="accent")
    c.text((0.0, H1 * S + 0.2), "at rest", pos="above")
    c.label((46 * S, H2 * S + 0.05), r"?", pos="above", gap=3)
