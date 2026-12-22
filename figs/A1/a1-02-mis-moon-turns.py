"""A1, Chapter 2, fig:ems-mis-moon-turns. The Moon at four places on its orbit, seen from the north, with a mark on
one face. (a) The real Moon turns once in each orbit (27.32 days against the stars, the sidereal month), so the
mark always faces the Earth. (b) A Moon that does not turn keeps the mark pointing one way in space, and the Earth
sees it only once a month, at the place on the right. Not to scale.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style, tint

RO, RE, RM = 1.0, 0.28, 0.17
PLACES = (0, 90, 180, 270)

ALT = ("Two panels, each a view from the north, not to scale, with the Earth in the middle and the Moon at four "
       "places on a circle around it, moving anticlockwise. A short thick mark on the Moon shows one face. (a) The "
       "real Moon turns once in each orbit, and the mark points at the Earth at all four places. (b) A Moon that "
       "does not turn: the mark points to the left at all four places, so it faces the Earth only at the place on "
       "the right and faces away from it at the place on the left.")


def panel(c, turns: bool):
    c.circle((0.0, 0.0), RO, color="muted", width=style.CONSTR, dash="dotted")
    for a0 in (30, 120, 210, 300):
        c.arc((0.0, 0.0), RO, a0, a0 + 25, color="ink", width=style.VECTOR, arrow="->")
    c.circle((0.0, 0.0), RE, color="ink", width=style.VECTOR, fill=tint("muted", 0.7))
    c.text((0.0, -RE), "Earth", pos="below", gap=2)
    for th in PLACES:
        u = np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])
        p = RO * u
        c.circle(p, RM, color="ink", width=style.VECTOR, fill="white")
        m = -u if turns else np.array([-1.0, 0.0])          # the direction of the marked face
        c.path([p + 0.3 * RM * m, p + RM * m], color="accent", width=3.0)
    k.not_to_scale(c, (0.0, -RO - RM - 0.2), pos="below")


@figure("a1-02-mis-moon-turns", size=(WIDE, 2.25), panels=2, alt=ALT)
def mis_moon_turns(a, b):
    panel(a, True)
    a.caption = "turns once an orbit"
    panel(b, False)
    b.caption = "does not turn"
