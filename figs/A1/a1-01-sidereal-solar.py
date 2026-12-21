"""A1, Chapter 1, fig:sky-sidereal-solar. Why the solar day is longer than the sidereal day, not to scale.

The Earth E goes about the Sun S counterclockwise seen from the north, by 360/365.2422 = 0.986 degrees a day, and turns
the same way. At position 1 the arrow of the meridian of the observer points at the Sun and at a distant star behind
it. At position 2, one sidereal day later, the arrow points again at the star (the lines to the star are parallel),
but the Sun is off the arrow by the angle that the Earth moved on its orbit. The drawing opens that angle to 22 degrees
so that it can be seen. The extra turn of about 1 degree takes 235.91 s, about 4 minutes (der:sky-two-days).
"""

import math

import numpy as np

import _a1_01 as k

from phb.figlib import FULL, figure, style

T_SID = 86400 * 365.2422 / 366.2422
DAY_ANGLE = 360 / 365.2422
assert abs(T_SID - 86164.09) < 0.01 and abs(86400 - T_SID - 235.91) < 0.01
assert abs(DAY_ANGLE - 1.0) < 0.02 and abs(DAY_ANGLE / (360 / T_SID) / 60 - 3.93) < 0.01   # about 4 minutes

R = 3.0           # the radius of the orbit in the drawing
TH = 22.0         # the angle that the drawing gives to one day
RE = 0.26         # the radius of the Earth in the drawing
S = np.array([0.0, 0.0])


def on_orbit(a: float) -> np.ndarray:
    return R * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


E1, E2 = on_orbit(-90), on_orbit(-90 + TH)
UP = np.array([0.0, 1.0])

ALT = ("A drawing, not to scale, of the Sun S and an arc of the orbit of the Earth, with the Earth at two places. At "
       "position 1 an arrow from the Earth, the meridian of the observer, points straight at the Sun and at a distant "
       "star far beyond it. At position 2, one sidereal day later, the Earth has turned once and the arrow points "
       "again at the star along a parallel line, but the Sun is now off the arrow by the angle that the Earth moved "
       "on its orbit, about 1 degree. The Earth must turn by that angle more, about 4 minutes, to bring the Sun "
       "back to the meridian.")


@figure("a1-01-sidereal-solar", size=(FULL, 2.9), alt=ALT)
def sidereal_solar(c):
    c.view(-3.3, 4.6, -3.75, 1.45)
    arc = [on_orbit(a) for a in np.linspace(-128, -28, 80)]
    c.path(arc, color="muted", width=style.CTRL, arrow="->")
    # the lines to the distant star: parallel, both straight up
    for e in (E1, E2):
        c.path([e + (0, RE), (e[0], 1.35)], color="muted", width=style.CONSTR, dash="dashed", arrow="->")
    c.text(((E1[0] + E2[0]) / 2, 1.35), "to a distant star", pos="above", gap=1.5, color="muted")
    k.sun(c, S, r=0.24, ray=0.12)
    c.label(S, "S", pos="above left", gap=11)
    # the angle that the Earth moves in a day, at the Sun and at position 2
    c.path([S, E2 - RE * (E2 - S) / R], color="muted", width=style.CONSTR)
    c.path([S, E1 + (0, RE)], color="muted", width=style.CONSTR)
    c.angle(S, E1, E2, r=30)
    c.label(S + 1.6 * (on_orbit(-90 + TH / 2) / R), r"\approx 1^\circ", pos="center", halo=True)
    c.angle(E2, E2 + UP, S, r=62, color="accent")
    c.label(E2 + (0.05, 1.25), r"\approx 1^\circ", pos="right", gap=3, color="accent", halo=True)
    for e, name in ((E1, "1"), (E2, "2")):
        c.circle(e, RE, color="ink", width=style.VECTOR, fill="white")
        c.arrow(e, e + 0.62 * UP, color="ink", width=1.0)
        c.arc(e, RE + 0.12, 200, 320, color="ink", width=style.CTRL, arrow="->")
        c.label(e, "E", pos="center", gap=0)
        c.label(e + (0, -RE - 0.14), name, pos="below", gap=2)
    c.text(E1 + (-0.5, -0.12), "Sun and star on the meridian", pos="left", gap=1)
    c.text(E2 + (0.42, 0.0), "one sidereal day later:", pos="right", gap=1)
    c.text(E2 + (0.42, -0.36), "star on the meridian, Sun not yet", pos="right", gap=1)
    k.not_to_scale(c, (-3.2, 1.2), pos="right")
