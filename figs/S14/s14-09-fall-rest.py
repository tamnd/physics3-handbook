"""S14, Chapter 9, fig:wgt-fall-rest (sec:wgt-weight). One stone, twice, with its forces beside it. (a) It falls without
air: the weight is the only force, and the acceleration is g, down. (b) It rests on an open hand: the weight, the
same arrow as in (a), and the push of the hand, up, of the same length. No numbers: the arrows of the two panels have
one scale, and the weight is 0.55 units long in both.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

FG = 0.55                     # the length of the weight, the same in both panels
R = 0.1                       # the stone in the scene
D = 0.06                      # the stone in the force diagram

ALT = ("Two panels. (a) On the left a stone in the air, with two faint copies of it higher up. On the right a small "
       "circle with one arrow down from it, marked weight, and a thin arrow beside it pointing down, marked a = g. "
       "(b) On the left the stone lies on an open hand. On the right a small circle with an arrow up, marked push of "
       "the hand, and an arrow down of the same length, marked weight.")


def hand(c, x, y):
    """An open hand from the left, palm up, with the top of the palm at height y and its tip at x."""
    c.path([(x - 0.75, y - 0.16), (x - 0.38, y - 0.12), (x - 0.38, y - 0.1), (x - 0.75, y - 0.06)], color="ink",
           width=style.CTRL, closed=True, fill="muted!15")
    c.rounded_rect(x - 0.42, y - 0.15, x, y, 0.045, color="ink", width=style.CTRL, fill="muted!15")
    c.path([(x - 0.3, y - 0.02), (x - 0.22, y + 0.05), (x - 0.16, y + 0.04), (x - 0.2, y - 0.02)], color="ink",
           width=style.CTRL, closed=True, fill="muted!15")


@figure("s14-09-fall-rest", size=(4.6, 2.0), panels=2, alt=ALT)
def fall_rest(a, b):
    a.caption = "falls"
    s = np.array([0.0, 0.95])
    for k, dy in ((40, 0.5), (60, 0.26)):
        a.circle(tuple(s + (0.0, dy)), R, color=f"muted!{k}", width=style.CONSTR)
    ph.ball(a, tuple(s), r=R)
    p = np.array([0.75, 1.0])
    a.circle(tuple(p), D, color="ink", width=style.CTRL, fill="muted!35")
    ph.force(a, p - (0.0, D), (0.0, -FG), kind="weight")
    a.text(tuple(p - (0.0, D + FG / 2)), "weight", pos="right", gap=4, color="series1")
    a.arrow((1.45, 1.15), (1.45, 0.75), color="ink", width=style.CTRL, label="a = g", pos="right")

    b.caption = "rests on a hand"
    hand(b, 0.18, 0.84)
    ph.ball(b, (0.0, 0.84 + R), r=R)
    p = np.array([0.75, 1.0])
    b.circle(tuple(p), D, color="ink", width=style.CTRL, fill="muted!35")
    ph.force(b, p + (0.0, D), (0.0, FG), kind="push")
    ph.force(b, p - (0.0, D), (0.0, -FG), kind="weight")
    b.text(tuple(p + (0.0, D + FG / 2)), "push of the hand", pos="right", gap=4)
    b.text(tuple(p - (0.0, D + FG / 2)), "weight", pos="right", gap=4, color="series1")
