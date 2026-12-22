"""S14, Chapter 6, fig:fst-lurch. The lurch, seen from the road (an inertial frame). (a) Before the brakes act: a
standing passenger moves with the floor of the bus; the open arrows of the passenger (above the head) and of the floor
(below it) are equal. (b) While the bus brakes: the floor is slower (a shorter arrow); the friction of the floor on
the shoes points back (a solid force arrow at the feet); the upper body keeps its velocity (the same arrow as in (a)),
so the passenger leans forward. No forward force is drawn, because there is none. A sketch, no scale.
"""

from _s14_06a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

V = 1.0             # the length of the arrow of the first velocity
VB = 0.6            # the length of the arrow of the floor while the bus brakes

ALT = ("Two panels, a standing passenger on the floor of a bus that moves to the right, seen from the road. (a) "
       "Before braking: the passenger stands upright. An open arrow above the head and an open arrow below the floor "
       "have the same length. (b) While the bus brakes: the arrow below the floor is shorter, an arrow at the feet "
       "points back, marked friction of the floor, and the arrow above the head keeps its length. The passenger leans "
       "forward.")


def panel(c, lean, vb, braking):
    ph.ground(c, -1.0, 1.9, 0.0)
    ph.person(c, (0.0, 0.0), h=1.7, arm=-70.0, lean=lean)
    head_x = lean * 1.7 * 0.9
    open_arrow(c, (head_x - 0.2, 2.0), (head_x - 0.2 + V, 2.0), w=0.035, head=0.15)
    open_arrow(c, (-0.6, -0.4), (-0.6 + vb, -0.4), color="ink", w=0.035, head=0.15)
    if braking:
        ph.force(c, (0.0, 0.06), (-0.75, 0.0), color="ink")
        c.text((-0.8, 0.12), "friction of the floor", pos="above left")
    return head_x


@figure("s14-06-lurch", size=(5.2, 2.6), panels=2, alt=ALT)
def lurch(a, b):
    hx = panel(a, 0.0, V, False)
    a.text((hx - 0.2 + V, 2.0), "passenger", pos="right")
    a.text((-0.6 + V, -0.4), "floor", pos="right")
    panel(b, 0.3, VB, True)
