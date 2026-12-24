"""B1, Chapter 10, fig:col-coin, Section 3 (the coin in the mug), the second Predict of the opening. A mug in
section, inner width 3 and height 2.2 (arbitrary units), a coin at x = 0.4 on the bottom, and an eye at (5, 3.44).
(a) Empty: the straight line from the coin to the eye meets the right wall at y = 1.97, below the rim at 2.2, so
the coin is hidden. (b) Water to y = 2.0 (n = 1.333): the ray from the coin at 42 degrees from the normal leaves the
surface at 63.1 degrees (_b1_10.snell), passes the rim at y = 2.43 and reaches the eye. Dashed: the line along which
the eye sees the coin, traced back to the line x = 0.4 at y = 1.57."""

import math

from phb.figlib import figure

from _b1_10 import snell

ALT = ("Two panels, each with a mug drawn in section as a U shape, a coin as a short thick bar on the bottom near "
       "the left wall, and an eye outside to the upper right. Panel a, labelled empty: a straight line from the coin "
       "toward the eye stops at the right wall below the rim, and a dashed line goes on from there to the eye. Panel b, labelled with water: the mug is filled "
       "nearly to the rim. A ray goes from the coin up to the surface, bends there toward the horizontal, passes "
       "just over the rim and reaches the eye. A dashed line continues the last part of the ray back into the "
       "water to a hollow dot above the coin.")

W, H, WL = 3.0, 2.2, 2.0
COIN = (0.4, 0.05)
TW = 42.0
TA = snell(TW, 1.333, 1.0)
XP = COIN[0] + (WL - COIN[1]) * math.tan(math.radians(TW))
K = 1 / math.tan(math.radians(TA))          # rise of the air ray per unit of x
EYE = (5.0, WL + (5.0 - XP) * K)
Y_RIM_B = WL + (W - XP) * K
Y_RIM_A = COIN[1] + (W - COIN[0]) * (EYE[1] - COIN[1]) / (EYE[0] - COIN[0])
Y_SEEN = WL - (XP - COIN[0]) * K
assert round(TA, 1) == 63.1 and round(EYE[1], 2) == 3.44
assert Y_RIM_A < H - 0.2 and Y_RIM_B > H + 0.2


def mug(c, water):
    if water:
        c.region([(0, 0), (W, 0), (W, WL), (0, WL)], color="accent", k=0.85)
        c.segment((0, WL), (W, WL), color="accent", width=0.6)
    c.polyline([(0, H), (0, 0), (W, 0), (W, H)], color="ink", width=2.0)
    c.segment((COIN[0] - 0.18, COIN[1]), (COIN[0] + 0.18, COIN[1]), color="ink", width=3.5)
    c.circle(EYE, 0.12, color="ink")
    c.point(EYE, r=1.2)
    c.text((EYE[0], EYE[1] + 0.15), "eye", pos="above")
    c.text((COIN[0], 0), "coin", pos="below")
    c.view(-0.3, 5.6, -0.5, 4.0)


@figure("b1-10-coin", size=(5.2, 2.3), panels=2, share=False, alt=ALT)
def coin(a, b):
    mug(a, False)
    a.segment(COIN, (W, Y_RIM_A), color="accent", width=1.0)
    a.segment((W, Y_RIM_A), EYE, color="muted", width=0.6, dash="dashed")
    a.caption = "empty"
    mug(b, True)
    b.segment(COIN, (XP, WL), color="accent", width=1.2)
    b.arrow((XP, WL), EYE, color="accent", width=1.2)
    b.segment((XP, WL), (COIN[0], Y_SEEN), color="muted", width=0.6, dash="dashed")
    b.point((COIN[0], Y_SEEN), hollow=True, r=2.2)
    b.caption = "with water"
