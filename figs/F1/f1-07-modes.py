"""F1, Chapter 7, fig:scl-modes. The lowest mode of a string held at its two ends (a half sine) and of a beam held at
one end (the first mode of a cantilever, beta L = 1.8751040687), each in its two extreme positions, solid and dashed.
The beam moves most at its free end. Not to scale.
"""

import math

from phb.figlib import FULL, figure, tint

BETA = 1.8751040687
SIG = (math.cosh(BETA) + math.cos(BETA)) / (math.sinh(BETA) + math.sin(BETA))
YM, AMP = 1.2, 0.35                         # the rest line and the largest motion on the page
S0, S1 = 0.35, 2.35                         # the ends of the string
B0, B1 = 3.25, 5.05                         # the clamped end and the free end of the beam

ALT = ("Two drawings side by side. On the left, a string marked string is held at its two ends and bows up in one "
       "arch, with the arch down shown dashed. On the right, a beam marked beam is held at its left end in a block "
       "and bends up, with the bend down dashed; it moves most at its free right end. A double arrow under each is "
       "marked L.")


def cantilever(x):
    """The first mode of a cantilever at x in [0, 1], with the value 1 at the free end."""
    b = BETA * x
    phi = math.cosh(b) - math.cos(b) - SIG * (math.sinh(b) - math.sin(b))
    return phi / 2.0


@figure("f1-07-modes", size=(FULL, 2.2), alt=ALT)
def modes(c):
    n = 60
    for sgn, dash in ((1, "solid"), (-1, "dashed")):
        c.path([(S0 + (S1 - S0) * k / n, YM + sgn * AMP * math.sin(math.pi * k / n)) for k in range(n + 1)],
               color="accent", width=1.2, dash=dash)
        c.path([(B0 + (B1 - B0) * k / n, YM + sgn * AMP * cantilever(k / n)) for k in range(n + 1)],
               color="accent", width=1.6, dash=dash)
    for x in (S0, S1):
        c.path([(x - 0.06, YM - 0.12), (x, YM), (x + 0.06, YM - 0.12)], color="ink", width=0.7, closed=True,
               fill=tint("ink", 0.6))
    c.path([(B0 - 0.3, YM - 0.3), (B0, YM - 0.3), (B0, YM + 0.3), (B0 - 0.3, YM + 0.3)], color="ink", width=0.7,
           closed=True, fill=tint("ink", 0.6))
    c.text(((S0 + S1) / 2, YM + AMP), "string", pos="above", gap=4)
    c.text(((B0 + B1) / 2, YM + AMP), "beam", pos="above", gap=4)
    for x0, x1 in ((S0, S1), (B0, B1)):
        c.arrow((x0, YM - AMP - 0.2), (x1, YM - AMP - 0.2), both=True, width=0.5)
        c.label(((x0 + x1) / 2, YM - AMP - 0.2), "L", pos="below", gap=2)
