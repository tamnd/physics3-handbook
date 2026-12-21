"""A1, Chapter 1, fig:sky-exr-mars-sol. Mars on its orbit at the start and the end of one sol, not to scale.

Mars M goes about the Sun S in 686.98 d and turns in 24.6229 h relative to the stars, both counterclockwise seen from
the north (exr:sky-mars-sol). At the start of the sol the arrow of a meridian of Mars points at the Sun and at a
distant star behind it. After one turn relative to the stars (dashed arrow) it points again at the star; Mars must turn
a little more, by the angle it moved on its orbit, before the arrow points at the Sun again, at the end of the sol.
That angle is 360 / 686.98 x 1.0275 = 0.54 degrees; the drawing opens it to 22 degrees.
"""

import math

import numpy as np

import _a1_01 as k

from phb.figlib import WIDE, figure, style

T_SID = 24.6229 / 24
T_SOL = 1 / (1 / T_SID - 1 / 686.98)
assert abs(T_SOL * 24 - 24.6597) < 0.0005          # the solution of exr:sky-mars-sol
assert abs(360 * T_SOL / 686.98 - 0.54) < 0.005

R, TH, RM = 3.0, 22.0, 0.24
S = np.array([0.0, 0.0])
UP = np.array([0.0, 1.0])


def on_orbit(a: float) -> np.ndarray:
    return R * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])


M1, M2 = on_orbit(-90), on_orbit(-90 + TH)

ALT = ("A drawing, not to scale, of the Sun S and an arc of the orbit of Mars, with Mars at the start and at the end "
       "of one sol. At the start an arrow on Mars, a meridian, points at the Sun and at a distant star beyond it. At "
       "the end, a dashed arrow parallel to the first shows Mars after one turn relative to the stars, still pointing "
       "at the star; a solid arrow, turned a little more, points at the Sun again.")


@figure("a1-01-exr-mars-sol", size=(WIDE, 2.6), alt=ALT)
def mars_sol(c):
    c.view(-2.6, 4.1, -3.6, 1.45)
    c.path([on_orbit(a) for a in np.linspace(-120, -30, 70)], color="muted", width=style.CTRL, arrow="->")
    for m in (M1, M2):
        c.path([m + (0, 0.75), (m[0], 1.35)], color="muted", width=style.CONSTR, dash="dashed", arrow="->")
    c.text(((M1[0] + M2[0]) / 2, 1.35), "to a distant star", pos="above", gap=1.5, color="muted")
    k.sun(c, S, r=0.24, ray=0.12)
    c.label(S, "S", pos="above left", gap=11)
    c.path([S, M2 - RM * (M2 - S) / R], color="muted", width=style.CONSTR)
    to_sun = (S - M2) / np.linalg.norm(S - M2)
    for m, name, pos in ((M1, "start of the sol", "left"), (M2, "end of the sol", "right")):
        c.circle(m, RM, color="ink", width=style.VECTOR, fill="white")
        c.arc(m, RM + 0.12, 200, 320, color="ink", width=style.CTRL, arrow="->")
        c.label(m, "M", pos="center", gap=0)
        c.text(m + (-RM - 0.2 if pos == "left" else RM + 0.2, -0.12), name, pos=pos, gap=1)
    c.arrow(M1, M1 + 0.62 * UP, color="ink", width=1.0)
    c.arrow(M2, M2 + 0.62 * UP, color="ink", width=1.0, dash="dashed")
    c.arrow(M2, M2 + 0.62 * to_sun, color="accent", width=1.0)
    c.angle(M2, M2 + UP, S, r=40, color="accent")
    c.text(M2 + (0.12, 0.62), "after one turn relative to the stars", pos="right", gap=1, halo=True)
    k.not_to_scale(c, (-2.3, 1.2), pos="right")
