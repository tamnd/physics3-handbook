"""S14, Chapter 8, fig:trd-internal (sec:trd-systems, the opening). One push, two systems. (a) A girl stands in a small
cart and pushes its tall front wall with her hands: the push of her hands on the wall, F_HW, and the push of the wall
on her hands, F_WH (one stroke each, an interaction pair; H for the hands, W for the wall), are both inside the dashed
boundary of the system girl + cart, so they are internal. (b) The girl stands on the floor behind the empty cart and
pushes its back wall: the boundary holds the cart only, the push of her hands on the cart, F_HC (C for the cart),
comes from outside it and is external, and the cart speeds up (thin arrow a). The arrows are not to scale; the three
pushes have the same length.
"""

import numpy as np

from _s14_03a import acc_arrow
from _s14_08a import dashed_box, pair_marks

from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 1.0                     # the height of the girl
P = 0.2                     # the length of each push arrow (not to scale)
DY = 0.04                   # the two arrows of the pair, a little below and above the hand
R = 0.05                    # the radius of a wheel
T = 0.035                   # the thickness of the floor and the walls of the cart
FL = 2 * R + T              # the height of the floor of the cart

ALT = ("Two panels. (a) A stick girl stands inside a small cart on wheels and pushes its tall front wall with her "
       "hands. From the wall an arrow points to the right, marked F H W. A little higher an arrow of the same "
       "length points to the left from her hands, marked F W H. Each has one small stroke across it. A dashed box "
       "marked system goes around the girl and the cart. (b) The girl stands on the floor behind the cart and "
       "pushes its tall back wall. From the wall an arrow points to the right, marked F H C. A dashed box marked "
       "system goes around the cart only, and the girl is outside it. A thin arrow marked a points to the right "
       "above the cart.")


def cart(c, x0, x1, back, front):
    """A small cart seen from the side: a floor from x0 to x1 at the height FL, a back wall and a front wall of the
    given heights above the floor, and two wheels under it."""
    c.path([(x0, FL + back), (x0, FL - T), (x1, FL - T), (x1, FL + front), (x1 - T, FL + front),
            (x1 - T, FL), (x0 + T, FL), (x0 + T, FL + back)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!35")
    for x in (x0 + 0.12, x1 - 0.12):
        c.circle((x, FL - T - R), R, color="ink", width=style.VECTOR, fill="ink!70")


@figure("s14-08-internal", size=(5.3, 2.1), panels=2, ratios=(1.0, 1.1), alt=ALT)
def internal(a, b):
    ph.ground(a, -0.45, 0.75, 0.0)
    hand = ph.person(a, (0.0, FL), h=H, arm=0.0, lean=0.02)
    wall = hand[0] + 0.005
    cart(a, -0.32, wall + T, back=0.22, front=hand[1] - FL + 0.06)
    on_wall, on_hand = np.array([wall, hand[1] - DY]), np.array([hand[0], hand[1] + DY])
    ph.force(a, on_wall, (P, 0.0), kind="push")
    ph.force(a, on_hand, (-P, 0.0), kind="push")
    pair_marks(a, on_wall, (P, 0.0))
    pair_marks(a, on_hand, (-P, 0.0))
    a.label(tuple(on_wall + (0.8 * P, 0.0)), r"\mathbf{F}_\text{HW}", pos="below", gap=3)
    a.label(tuple(on_hand - (0.4 * P, 0.0)), r"\mathbf{F}_\text{WH}", pos="above", gap=3)
    top = FL + 1.08 * H
    dashed_box(a, -0.4, 0.03, wall + P + 0.1, top)
    a.text((wall + P + 0.1, top - 0.08), "system", pos="right", gap=3)

    ph.ground(b, -0.3, 1.2, 0.0)
    hand = ph.person(b, (0.0, 0.0), h=H, arm=0.0, lean=0.02)
    x0 = hand[0] + 0.005
    cart(b, x0, x0 + 0.62, back=hand[1] - FL + 0.08, front=0.22)
    ph.force(b, (x0, hand[1]), (P, 0.0), kind="push")
    b.label((x0 + 0.75 * P, hand[1]), r"\mathbf{F}_\text{HC}", pos="below", gap=3)
    dashed_box(b, x0 - 0.03, 0.03, x0 + 0.7, hand[1] + 0.18)
    b.text((x0 + 0.7, hand[1] + 0.1), "system", pos="right", gap=3)
    ya = hand[1] + 0.32
    acc_arrow(b, (x0 + 0.2, ya), (x0 + 0.55, ya))
    b.label((x0 + 0.55, ya), r"\mathbf{a}", pos="right", gap=2)
