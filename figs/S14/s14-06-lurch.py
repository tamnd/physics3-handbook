"""S14, Chapter 6, fig:fst-lurch. The lurch, seen from the road (an inertial frame). (a) Before the brakes act: a
standing passenger moves with the floor of the bus; the open arrows of the passenger (above the head) and of the floor
(below it) are equal. (b) While the bus brakes: the floor is slower (a shorter arrow); the friction of the floor on
the shoes points back (a solid force arrow at the feet); the upper body keeps its velocity (the same arrow as in (a)),
so the whole passenger turns forward about the feet. No forward force is drawn, because there is none. A sketch, no scale.
"""

import math

import numpy as np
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


def tilted_person(c, h, tilt):
    """A stick person of height h with the feet about x = 0, the whole body turned forward (to the right) about the
    feet by `tilt` degrees, the arms hanging a little forward. Gives back the middle of the head."""
    u = np.array([math.sin(math.radians(tilt)), math.cos(math.radians(tilt))])
    hip, neck = 0.48 * h * u, 0.78 * h * u
    hr = 0.11 * h
    head = neck + (hr + 0.02 * h) * u
    c.circle(tuple(head), hr, color="ink", width=style.VECTOR, fill="white")
    for q in (neck, (-0.1 * h, 0.0), (0.1 * h, 0.0)):
        c.path([tuple(hip), tuple(q)], color="ink", width=style.CURVE)
    sh = neck - 0.05 * h * u
    for d in ((0.08 * h, -0.28 * h), (0.0, -0.3 * h)):
        c.path([tuple(sh), tuple(sh + np.array(d))], color="ink", width=style.CURVE)
    return head


def panel(c, tilt, vb, braking):
    """One panel; gives back the place of the tail of the arrow above the head."""
    ph.ground(c, -1.0, 1.9, 0.0)
    head = tilted_person(c, 1.7, tilt)
    p = (head[0] - 0.2, head[1] + 0.4)
    open_arrow(c, p, (p[0] + V, p[1]), w=0.035, head=0.15)
    open_arrow(c, (-0.6, -0.4), (-0.6 + vb, -0.4), color="ink", w=0.035, head=0.15)
    if braking:
        ph.force(c, (0.0, 0.06), (-0.75, 0.0), color="ink")
        c.text((-0.8, 0.12), "friction of the floor", pos="above left")
    return p


@figure("s14-06-lurch", size=(5.2, 2.6), panels=2, alt=ALT)
def lurch(a, b):
    p = panel(a, 0.0, V, False)
    a.text((p[0] + V, p[1]), "passenger", pos="right")
    a.text((-0.6 + V, -0.4), "floor", pos="right")
    panel(b, 20.0, VB, True)
