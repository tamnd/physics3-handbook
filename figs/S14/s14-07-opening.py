"""S14, Chapter 7, fig:snd-opening. A student walks along the floor and pulls a toy cart with a rubber band, which she
keeps at the same stretch (the question of the chapter). A phone lies in a box on the cart. A callout shows the
screen of the phone: a graph of the acceleration against the time that rises at the start and then stays flat. The
open arrow is the velocity of the cart. No scale and no numbers: a picture, not a measurement.
"""

import numpy as np

from _s14_02a import open_arrow
from _s14_07a import band, phone

from phb.figlib import figure, style
from phb.figlib import physics as ph

CX, CW, CH = 1.55, 1.0, 0.3     # the middle of the cart, its width and the height of its body
PH = 1.75                       # the height of the student
SX = 4.35                       # the feet of the student

ALT = ("A toy cart on a floor, seen from the side, with a phone in an open box on top of it. A stretched rubber "
       "band runs from the front of the cart to the hand of a student, who walks ahead of the cart. Above the cart "
       "an open arrow points forward, marked v. A callout from the phone shows its screen: a graph of a against t, "
       "where the line rises at the start and then stays flat. A bracket below the band is marked same stretch.")


@figure("s14-07-opening", size=(5.2, 2.6), alt=ALT)
def opening(c):
    ph.ground(c, -0.1, 5.0, 0.0)
    body = ph.cart(c, (CX, 0.0), w=CW, h=CH, color="muted")
    top = body.side("top")
    # the box with the phone in it
    bx0, bx1, by1 = top[0] - 0.3, top[0] + 0.3, top[1] + 0.16
    c.path([(bx0, by1), (bx0, top[1]), (bx1, top[1]), (bx1, by1)], color="ink", width=style.VECTOR, fill="white")
    phone(c, (top[0], top[1] + 0.05), w=0.44, h=0.06)
    # the hook, the band and the student
    hook = body.side("right")
    c.path([tuple(hook), (hook[0] + 0.1, hook[1])], color="ink", width=style.VECTOR)
    hand = ph.person(c, (SX, 0.0), h=PH, arm=-150.0, lean=0.1)
    p = (hook[0] + 0.1, hook[1])
    band(c, p, tuple(hand), w=0.03)
    # a bracket along the band: the same stretch
    d = np.array(hand) - np.array(p)
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    a, b = np.array(p) - 0.17 * n, np.array(hand) - 0.17 * n
    c.path([tuple(np.array(p) - 0.09 * n), tuple(a), tuple(b), tuple(np.array(hand) - 0.09 * n)], color="muted",
           width=style.CTRL)
    c.text(tuple((a + b) / 2), "same stretch", pos="below right", gap=3)
    # the velocity of the cart
    yv = top[1] + 0.45
    open_arrow(c, (CX - 0.2, yv), (CX + 0.75, yv), color="ink", w=0.035, head=0.14)
    c.label((CX + 0.75, yv), r"\mathbf{v}", pos="right", gap=3)
    # the callout: the screen of the phone with a graph of a against t
    x0, y0, x1, y1 = -0.1, 1.45, 1.35, 2.55
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink", width=style.VECTOR, fill="white")
    c.path([(x0 + 0.6, y0), (top[0] - 0.12, top[1] + 0.1)], color="muted", width=style.CTRL)
    f = ph.Frame(c, (0, 1), (0, 1), box=(x0 + 0.2, y0 + 0.2, x1 - 0.25, y1 - 0.2))
    c.path([f(0, 0), f(1, 0) + (0.08, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([f(0, 0), f(0, 1) + (0, 0.06)], color="ink", width=style.AXIS, arrow="->")
    c.label(f(1, 0) + (0.08, 0), "t", pos="right", gap=2)
    c.label(f(0, 1) + (0, 0.06), "a", pos="right", gap=3)
    c.path([f(0, 0), f(0.05, 0.02), f(0.12, 0.62), f(0.2, 0.58), f(0.3, 0.6), f(0.45, 0.59), f(0.6, 0.61),
            f(0.75, 0.6), f(0.95, 0.6)], color="accent", width=style.CURVE)
