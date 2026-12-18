"""M1, Chapter 12, fig:exr-spring-orbit. The effective potential energy of a body held by a spring to a fixed point.

For the force F = -k r, U_eff = L^2 / (2 m r^2) + k r^2 / 2, drawn in the units k = 1 and L^2 / m = 1: the barrier
and the spring term are dashed, their sum is solid, with its minimum at r_c = 1. A level E = 1.6 meets the curve at
two turning points, so the orbit is bound for every energy (@exr:spring-orbit). The program checks the turning points.
"""

import math

from phb.figlib import HALF, figure, style


def ueff(r):
    return 0.5 / r ** 2 + 0.5 * r ** 2


EL = 1.6
R1 = math.sqrt(EL - math.sqrt(EL * EL - 1))
R2 = math.sqrt(EL + math.sqrt(EL * EL - 1))
assert abs(ueff(R1) - EL) < 1e-12 and abs(ueff(R2) - EL) < 1e-12
X1, Y1 = 2.4, 3.0

ALT = ("A graph of energy against r. A dashed curve falls from the top near r = 0, a dashed parabola rises from "
       "zero, and their sum is a solid U-shaped well with its lowest point at r_c. A horizontal line E cuts the well "
       "at two points, r_1 and r_2.")


@figure("m1-12-exr-spring-orbit", size=(HALF, 2.2), aspect="auto", alt=ALT)
def spring_orbit(c):
    c.view(-0.2, X1 + 0.45, -0.35, Y1 + 0.3)
    c.axes(0, X1, 0, Y1, xlabel="r", ylabel="U", xticks=(), yticks=(), over=0.15)
    c.function(lambda r: 0.5 / r ** 2, 0.41, X1, color="muted", width=style.CTRL, dash="dashed")
    c.function(lambda r: 0.5 * r * r, 0.0, X1, color="muted", width=style.CTRL, dash="dashed")
    c.function(ueff, 0.42, X1, color="accent", width=style.CURVE)
    c.label((0.5, ueff(0.5)), r"U_\mathrm{eff}", pos="right", color="accent")
    c.segment((R1, EL), (R2, EL), width=style.VECTOR)
    c.label(((R1 + R2) / 2, EL), "E", pos="above")
    c.point((1.0, 1.0), r=1.8, color="accent")
    for r, name in ((R1, "r_1"), (1.0, "r_c"), (R2, "r_2")):
        c.segment((r, ueff(r) if name == "r_c" else EL), (r, 0), color="muted", width=style.CONSTR, dash="dotted")
        c.label((r, 0), name, pos="below")
    for r in (R1, R2):
        c.point((r, EL), r=1.8)
