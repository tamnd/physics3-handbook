"""S14, Chapter 9, fig:wgt-exr-shelf (exr:wgt-shelf, made up). A girl stands at rest on a bathroom scale on a level
floor, with one arm raised above her head. (a) Her hand presses up on the bottom of a shelf fixed to a wall in front
of her, above her head: one push arrow up from her hand, the push of the hands on the shelf, 90 N (SHELF_PUSH of
_s14_09c). (b) Her hand holds a long bar fixed to a wall further in front of her, above her head: one arrow down from
her hand, the pull of the hands on the bar, 120 N (SHELF_PULL). Only these forces are drawn: the problem asks for
the forces on her. One canvas in inches.
"""

import math

import numpy as np
from _s14_09c import SHELF_PULL, SHELF_PUSH, bath_scale

from phb.figlib import figure, style
from phb.figlib import physics as ph

HP = 1.3                      # the height of the girl
UPPER, FORE = 0.22, 0.36      # the upper arm and the forearm, a bent arm that reaches above the head
A_UP, A_FORE = 35.0, 75.0     # their angles in degrees: the upper arm passes in front of the face
L = 0.4                       # the length of each arrow
X2 = 1.75                     # the middle of the scale in (b)

assert (SHELF_PUSH, SHELF_PULL) == (90.0, 120.0)

ALT = ("Two drawings of a stick girl who stands on a bathroom scale on a hatched floor, with one arm raised above "
       "her head. (a) Her hand presses up on the bottom of a shelf fixed to a wall in front of her, above her head. "
       "An arrow points up from her hand, marked push of the hands, 90 N. (b) Her hand holds a long bar fixed to a "
       "wall further in front of her, above her head. An arrow points down from her hand, marked pull of the hands, "
       "120 N.")


def stick_girl(c, p):
    """A stick person of height HP with the feet at p, as ph.person draws one, but with the front arm bent up so
    that the hand is above the head. Gives back the hand."""
    x, y = float(p[0]), float(p[1])
    hr = 0.11 * HP
    hip, neck = np.array([x, y + 0.48 * HP]), np.array([x, y + 0.78 * HP])
    head = neck + (0, hr + 0.02 * HP)
    c.circle(head, hr, color="ink", width=style.VECTOR, fill="white")
    for q in (neck, (x - 0.13 * HP, y), (x + 0.13 * HP, y)):
        c.path([hip, q], color="ink", width=style.CURVE)
    sh = neck - (0, 0.05 * HP)
    elbow = sh + UPPER * np.array([math.cos(math.radians(A_UP)), math.sin(math.radians(A_UP))])
    hand = elbow + FORE * np.array([math.cos(math.radians(A_FORE)), math.sin(math.radians(A_FORE))])
    c.path([sh, elbow, hand], color="ink", width=style.CURVE)
    c.path([sh, sh + (-0.12 * HP, -0.26 * HP)], color="ink", width=style.CURVE)
    assert hand[1] > head[1] + hr + 0.05, "the hand must be above the head"
    assert math.dist(elbow, head) > hr + 0.05, "the elbow must clear the head"
    return hand


def girl(c, x, x1):
    """The floor from left of x to x1, the scale and the girl with her feet on it, centred on x. Gives back her
    raised hand."""
    ph.ground(c, x - 0.4, x1, 0.0)
    top = bath_scale(c, (x, 0.0), w=0.42)
    return stick_girl(c, (x, float(top[1])))


@figure("s14-09-exr-shelf", size=(4.5, 2.3), alt=ALT)
def shelf(c):
    c.text((-0.45, 2.2), "(a)", pos="right")
    xw = 0.92
    hand = girl(c, 0.0, xw)
    hx, hy = float(hand[0]), float(hand[1])
    ph.wall(c, xw, 0.0, hy + 0.18, side="right")    # below the label of the arrow
    c.path([(hx - 0.1, hy), (xw, hy), (xw, hy + 0.06), (hx - 0.1, hy + 0.06)], color="ink", width=style.CTRL,
           closed=True, fill="muted!35")
    tip = ph.force(c, (hx, hy), (0.0, L), kind="push")
    c.text(tuple(tip), "push of the hands, 90 N", pos="right", gap=4)

    c.text((X2 - 0.45, 2.2), "(b)", pos="right")
    xw = X2 + 2.15
    hand = girl(c, X2, xw)
    hx, hy = float(hand[0]), float(hand[1])
    ph.wall(c, xw, 0.0, 2.0, side="right")
    c.path([(hx - 0.06, hy - 0.025), (xw, hy - 0.025), (xw, hy + 0.025), (hx - 0.06, hy + 0.025)], color="ink",
           width=style.CTRL, closed=True, fill="muted!35")
    ph.force(c, (hx, hy), (0.0, -L), kind="push")
    c.text((hx + 0.04, hy - L / 2), "pull of the hands, 120 N", pos="right", gap=4)
