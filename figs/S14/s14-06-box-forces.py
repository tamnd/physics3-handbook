"""S14, Chapter 6, fig:inr-box-forces. Forces as arrows, each named by the body that exerts it. (a) A person pushes a
box along a floor; the open arrow is the velocity of the box. (b) The box with the four forces on it, drawn from its
middle: the push of the hand (forward), the friction of the floor (back), the pull of the Earth (down) and the push of
the floor (up). The lengths are a sketch, not a scale: the pull of the Earth and the push of the floor are equal, and
the push of the hand is larger than the friction, as for a box that speeds up a little.
"""

from _s14_06a import open_arrow

from phb.figlib import figure
from phb.figlib import physics as ph

W, H = 1.0, 0.8     # the box

ALT = ("Two panels. (a) A stick person on the left pushes a box to the right along a floor. Above the box an open "
       "arrow points to the right, marked v. (b) The same box alone on the floor, with four arrows from its middle: "
       "push of the hand to the right, friction of the floor to the left, pull of the Earth down, and push of the "
       "floor up.")


@figure("s14-06-box-forces", size=(5.2, 2.2), panels=2, ratios=(1.0, 1.5), alt=ALT)
def box_forces(a, b):
    hand = ph.person(a, (0.0, 0.0), h=1.6, arm=-50.0, lean=0.12)
    x0 = hand[0]
    ph.ground(a, -0.4, x0 + W + 0.5, 0.0)
    ph.block(a, (x0 + W / 2, H / 2), W, H)
    open_arrow(a, (x0 + 0.2, H + 0.25), (x0 + W - 0.1, H + 0.25), w=0.035, head=0.14)
    a.label((x0 + W - 0.1, H + 0.25), r"\mathbf{v}", pos="right", gap=3)

    m = (0.0, H / 2)
    ph.ground(b, -1.7, 1.6, 0.0)
    ph.block(b, m, W, H)
    ph.force(b, m, (1.55, 0.0))
    b.text((1.2, H / 2 + 0.05), "push of the hand", pos="above")
    ph.force(b, m, (-1.25, 0.0))
    b.text((-1.4, H / 2 + 0.05), "friction of the floor", pos="above")
    ph.force(b, m, (0.0, -1.0))
    b.text((0.08, H / 2 - 0.9), "pull of the Earth", pos="right")
    ph.force(b, m, (0.0, 1.0))
    b.text((0.0, H / 2 + 1.0), "push of the floor", pos="above")
    b.point(m, r=1.6)
