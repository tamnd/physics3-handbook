"""S14, Chapter 9, fig:wgt-exr-shelf (exr:wgt-shelf, made up). A girl stands at rest on a bathroom scale on a level
floor, with one arm raised. (a) Her hand presses up on the bottom of a shelf fixed to a wall in front of her: one push
arrow up from the top of the shelf, the push of the hands on the shelf, 90 N (SHELF_PUSH of _s14_09c). (b) Her hand
holds a long bar fixed to a wall further in front of her: one arrow down from the bar, a little in front of her hand,
the pull of the hands on the bar, 120 N (SHELF_PULL). Only these forces are drawn: the problem asks for the forces on her. One canvas in inches.
"""

from _s14_09c import SHELF_PULL, SHELF_PUSH, bath_scale

from phb.figlib import figure, style
from phb.figlib import physics as ph

HP = 1.3                      # the height of the girl
ARM = 45.0                    # the angle of her raised arm: below 52 degrees it passes beside the head
L = 0.4                       # the length of each arrow
X2 = 1.75                     # the middle of the scale in (b)

assert (SHELF_PUSH, SHELF_PULL) == (90.0, 120.0)

ALT = ("Two drawings of a stick girl who stands on a bathroom scale on a hatched floor, with one arm raised in "
       "front of her. (a) Her hand presses up on the bottom of a shelf fixed to a wall in front of her. An arrow "
       "points up from the top of the shelf, marked push of the hands, 90 N. (b) Her hand holds a long bar fixed to "
       "a wall further in front of her. An arrow points down from the bar, a little in front of her hand, marked pull "
       "of the hands, 120 N.")


def girl(c, x, x1):
    """The floor from left of x to x1, the scale and the girl with her feet on it, centred on x. Gives back her
    raised hand."""
    ph.ground(c, x - 0.4, x1, 0.0)
    top = bath_scale(c, (x, 0.0), w=0.42)
    return ph.person(c, (x, float(top[1])), h=HP, arm=ARM)


@figure("s14-09-exr-shelf", size=(4.5, 2.1), alt=ALT)
def shelf(c):
    c.text((-0.45, 2.0), "(a)", pos="right")
    xw = 0.92
    hand = girl(c, 0.0, xw)
    hx, hy = float(hand[0]), float(hand[1])
    ph.wall(c, xw, 0.0, 1.6, side="right")
    c.path([(hx - 0.1, hy), (xw, hy), (xw, hy + 0.06), (hx - 0.1, hy + 0.06)], color="ink", width=style.CTRL,
           closed=True, fill="muted!35")
    tip = ph.force(c, (hx, hy + 0.06), (0.0, L), kind="push")
    c.text(tuple(tip), "push of the hands, 90 N", pos="right", gap=4)

    c.text((X2 - 0.45, 2.0), "(b)", pos="right")
    xw = X2 + 2.15
    hand = girl(c, X2, xw)
    hx, hy = float(hand[0]), float(hand[1])
    ph.wall(c, xw, 0.0, 1.95, side="right")
    c.path([(hx - 0.06, hy - 0.025), (xw, hy - 0.025), (xw, hy + 0.025), (hx - 0.06, hy + 0.025)], color="ink",
           width=style.CTRL, closed=True, fill="muted!35")
    ph.force(c, (hx + 0.16, hy - 0.025), (0.0, -L), kind="push")
    c.text((hx + 0.16, hy - 0.025 - L / 2), "pull of the hands, 120 N", pos="right", gap=4)
