"""M1, Chapter 12, fig:effective-potential. The effective potential energy and four levels of energy.

U_eff(r) = L^2 / (2 m r^2) - G M m / r in the units G M m = 1 and L^2 / m = 1, so that the circular orbit has
r0 = 1 and the least energy E_min = -1/2. The two dashed curves are the barrier L^2 / (2 m r^2) and the pull
-G M m / r. The levels: E > 0 (one turning point, a hyperbola), E = 0 (one turning point at r0 / 2, a parabola),
E < 0 (two turning points r_p and r_a, an ellipse) and E = E_min (r stays at r0, a circle). The program solves for
the turning points and checks them against U_eff.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style


def ueff(r):
    return 0.5 / r ** 2 - 1 / r


E_HYP, E_ELL = 0.3, -0.3
RP = (1 - math.sqrt(1 + 2 * E_ELL)) / (-2 * E_ELL)
RA = (1 + math.sqrt(1 + 2 * E_ELL)) / (-2 * E_ELL)
RH = (-1 + math.sqrt(1 + 2 * E_HYP)) / (2 * E_HYP)
for r, e in ((RP, E_ELL), (RA, E_ELL), (RH, E_HYP), (0.5, 0.0)):
    assert abs(ueff(r) - e) < 1e-12
X0, X1, Y0, Y1 = 0.0, 5.2, -0.75, 0.85
R_BAR, R_PULL = 3.0, 2.6   # the dashed parts end here, clear of the labels E = 0 and E < 0
assert -1 / R_PULL < E_ELL and 0.5 / R_BAR ** 2 > 0.05

ALT = ("A graph of energy against distance r. A solid curve, the effective potential, falls steeply from the top, "
       "reaches a minimum at r0 and rises slowly toward zero. Two dashed curves show its parts: a positive one that "
       "grows near r = 0 and a negative one. Four horizontal lines show energies: a positive one that meets the curve "
       "once, the zero line that meets it once, a negative one that meets it twice at r_p and r_a, and the line "
       "through the minimum.")


@figure("m1-12-effective-potential", size=(FULL, 3.1), aspect="auto", alt=ALT)
def effective_potential(c):
    c.view(X0 - 0.3, X1 + 0.5, Y0 - 0.12, Y1 + 0.15)
    c.axes(X0, X1, Y0, Y1, xlabel="r", ylabel="U", xticks=(), yticks=(), over=0.2)
    c.function(lambda r: 0.5 / r ** 2, 0.77, R_BAR, color="muted", width=style.CTRL, dash="dashed")
    c.function(lambda r: -1 / r, 1.34, R_PULL, color="muted", width=style.CTRL, dash="dashed")
    c.function(ueff, 0.415, X1, color="accent", width=style.CURVE)
    c.label((0.82, 0.78), r"\dfrac{L^2}{2m r^2}", pos="right")
    c.label((R_PULL, -1 / R_PULL), r"-\dfrac{GMm}{r}", pos="below right")
    c.label((4.0, ueff(4.0)), r"U_\mathrm{eff}", pos="above", color="accent")
    # each energy level is labelled at the right end of its line, outside the curve
    c.segment((RH, E_HYP), (X1, E_HYP), width=style.VECTOR)
    c.label((X1, E_HYP), r"E>0", pos="right")
    c.label((X1, 0.0), r"E=0", pos="above left")
    c.segment((RP, E_ELL), (RA, E_ELL), width=style.VECTOR)
    c.segment((RA, E_ELL), (X1, E_ELL), width=style.CONSTR, dash="dotted")
    c.label((X1, E_ELL), r"E<0", pos="right")
    c.segment((0.75, -0.5), (1.35, -0.5), width=style.VECTOR)
    c.label((1.35, -0.5), r"E_\mathrm{min}", pos="right")
    for r, e in ((RH, E_HYP), (0.5, 0.0), (RP, E_ELL), (RA, E_ELL)):
        c.point((r, e), r=1.8)
    c.point((1.0, -0.5), r=1.8, color="accent")
    # drop lines from the turning points of E < 0 and from the minimum to the r axis, labels below the axis
    for r, name in ((RP, "r_p"), (RA, "r_a"), (1.0, "r_0")):
        c.segment((r, ueff(r) if name == "r_0" else E_ELL), (r, 0), color="muted", width=style.CONSTR, dash="dotted")
        c.label((r, 0), name, pos="below right")
