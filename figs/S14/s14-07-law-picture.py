"""S14, Chapter 7, fig:snd-law-picture. The second law as a picture, three panels, no scale. The open arrow is the
velocity, the solid arrows (accent) are forces, the thin arrow is the acceleration. (a) A puck seen from above that
moves up the page, with a net force to the right: the acceleration points to the right, across the motion. (b) A cart
that rolls to the right with a net force to the left: the acceleration points to the left. (c) A cart that rolls to
the right with two equal and opposite forces: the net force and the acceleration are zero.
"""

from _s14_02a import open_arrow
from _s14_03a import acc_arrow

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Three panels. (a) A puck seen from above, with an open arrow up the page marked v, a solid arrow to the right "
       "marked F net, and a thin arrow to the right marked a. (b) A cart on a floor with an open arrow to the right "
       "marked v, a solid arrow to the left marked F net, and a thin arrow to the left marked a. (c) A cart on a "
       "floor with an open arrow to the right marked v, and two solid arrows of the same length, one to the right "
       "and one to the left, marked F1 and F2. Under the cart: F net = 0 and a = 0.")

FNET, A, V = r"\mathbf{F}_\text{net}", r"\mathbf{a}", r"\mathbf{v}"


def cart_with_v(c):
    ph.ground(c, -1.0, 1.0, 0.0)
    body = ph.cart(c, (0.0, 0.0), w=0.8, h=0.28, color="muted")
    m = body.side("top") - (0, 0.14)
    open_arrow(c, (-0.3, 0.75), (0.45, 0.75), color="ink", w=0.035, head=0.13)
    c.label((0.45, 0.75), V, pos="right", gap=3)
    return m


@figure("s14-07-law-picture", size=(5.2, 2.0), panels=3, alt=ALT)
def law_picture(a, b, c):
    m = (0.0, 0.0)
    a.circle(m, 0.2, color="ink", width=1.0, fill="muted!45")
    open_arrow(a, (0.0, 0.3), (0.0, 1.05), color="ink", w=0.035, head=0.13)
    a.label((0.0, 1.05), V, pos="right", gap=3)
    ph.force(a, m, (0.8, 0.0), FNET, pos="above")
    acc_arrow(a, (0.0, -0.4), (0.55, -0.4), label=A, pos="below")
    a.path([(-0.9, -0.6), (-0.9, 1.2)], color=None)

    m = cart_with_v(b)
    ph.force(b, m, (-0.75, 0.0), FNET, pos="above")
    acc_arrow(b, (0.2, 1.15), (-0.35, 1.15), label=A, pos="left")

    m = cart_with_v(c)
    ph.force(c, m, (0.65, 0.0), r"\mathbf{F}_1", pos="above")
    ph.force(c, m, (-0.65, 0.0), r"\mathbf{F}_2", pos="above")
    c.label((0.0, -0.15), r"\mathbf{F}_\text{net} = 0,\ \mathbf{a} = 0", pos="below", gap=3)
