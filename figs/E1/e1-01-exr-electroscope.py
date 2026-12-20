"""E1, Chapter 1, fig:chg-exr-electroscope. A positive electroscope before (a) and after (b) a rod of unknown charge
comes near the ball. The leaves carry plus signs and spread 30 degrees each from the rod in (a), and 14 degrees in
(b). The rod carries a question mark; the figure gives no answer.
"""

import math

from _e1_01 import sign

from phb.figlib import figure, style, tint

ALT = ("Two panels of a positive electroscope. In the first the leaves spread with plus signs on them. In the second "
       "a rod marked with a question mark is near the ball, and the leaves are closer together.")

LEAF = 1.1


def electroscope(c, spread, ball_signs):
    # the jar and the insulating stopper
    c.rounded_rect(-1.4, -3.4, 1.4, -0.4, 0.25, color="muted", width=style.VECTOR, fill=tint("light", 0.7))
    c.rounded_rect(-0.35, -0.55, 0.35, -0.15, 0.05, color="ink", width=style.CTRL, fill=tint("series2", 0.6))
    # the metal rod and the ball
    c.segment((0, 0.0), (0, -2.0), color="ink", width=1.6)
    c.circle((0, 0.4), 0.4, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    if ball_signs:
        for p in ((-0.17, 0.47), (0.17, 0.47), (0, 0.22)):
            sign(c, p, +1, size="small")
    # the two leaves, hinged at the bottom of the rod
    top = (0, -2.0)
    for s in (-1, 1):
        a = math.radians(spread)
        end = (s * LEAF * math.sin(a), -2.0 - LEAF * math.cos(a))
        c.segment(top, end, color="series2", width=2.2)
        mid = (0.55 * end[0] + s * 0.17 * math.cos(a), -2.0 + 0.55 * (end[1] + 2.0) + 0.17 * math.sin(a))
        sign(c, mid, +1, size="small")


@figure("e1-01-exr-electroscope", size=(3.6, 2.2), panels=2, alt=ALT)
def exr_electroscope(a, b):
    electroscope(a, 30, True)
    a.caption = "before"
    electroscope(b, 14, False)
    # the rod comes in from the left at the height of the ball, so that both panels have the same height
    b.rounded_rect(-2.3, 0.25, -0.65, 0.55, 0.15, color="ink", width=style.CTRL, fill=tint("muted", 0.8))
    b.text((-2.3, 0.4), "?", pos="left", size="small")
    b.caption = "rod near"
