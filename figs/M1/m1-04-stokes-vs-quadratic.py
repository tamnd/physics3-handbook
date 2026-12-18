"""M1, Chapter 4, fig:stokes-vs-quadratic. Linear and quadratic drag on a ball of diameter 1 cm in air, on log axes.

Air at 20 degC (RHO_AIR, ETA_AIR of _m1_04). Linear (Stokes) drag 3 pi eta d v and quadratic drag 1/2 C_D rho A v^2 with
C_D = 0.47 are equal at v = 24 eta/(C_D rho d) = 7.7 cm/s. Each law is drawn solid where it is the larger one, and
dashed where it is not.
"""

import math

from _m1_04 import DRAG, ETA_AIR, RHO_AIR, Frame

from phb.figlib import WIDE, figure, style

D, CD = 0.01, 0.47
A = math.pi * D * D / 4


def lin(v):
    return 3 * math.pi * ETA_AIR * D * v


def quad(v):
    return 0.5 * CD * RHO_AIR * A * v * v


VX = 24 * ETA_AIR / (CD * RHO_AIR * D)
assert abs(VX - 0.0769) < 5e-4 and abs(lin(VX) - quad(VX)) < 1e-15

ALT = ("A graph on logarithmic axes of the drag force in newtons, from 10 to the minus 9 to 1, against the speed in "
       "metres per second, from 0.01 to 100, for a ball of 1 centimetre in air. The linear drag is a straight line of "
       "slope 1 and the quadratic drag a straight line of slope 2. They cross at 7.7 centimetres per second. Below "
       "this speed the linear line is the higher one; above it the quadratic line is higher.")

X0, X1, Y0, Y1 = -2, 2, -9, 0


@figure("m1-04-stokes-vs-quadratic", size=(WIDE, 2.6), alt=ALT)
def stokes_quad(c):
    f = Frame(c, (X0, X1), (Y0, Y1), (0, 0, 6.0, 4.0))
    f.axes(xlabel="v\\,(\\mathrm{m/s})", ylabel="F_D\\,(\\mathrm{N})", xticks=list(range(X0, X1 + 1)),
           xticklabels=["10^{-2}", "10^{-1}", "1", "10", "10^{2}"], yticks=list(range(Y0, Y1 + 1)),
           yticklabels=["10^{-9}", "", "", "10^{-6}", "", "", "10^{-3}", "", "", "1"])
    lx = math.log10(VX)

    def g(fn):
        return lambda x: math.log10(fn(10 ** x))
    c.curve(f.fn(g(lin), X0, lx), color=DRAG, width=style.VECTOR)
    c.curve(f.fn(g(lin), lx, X1), color=DRAG, width=style.CURVE, dash="dashed")
    c.curve(f.fn(g(quad), lx, X1), color=DRAG, width=style.VECTOR)
    c.curve(f.fn(g(quad), X0, lx), color=DRAG, width=style.CURVE, dash="dashed")
    ly = math.log10(lin(VX))
    c.helper(f(lx, Y0), f(lx, ly))
    c.point(f(lx, ly), color=DRAG, r=2.0)
    c.label(f(lx, Y0 + 0.5), "7.7\\,\\mathrm{cm/s}", pos="right", size="footnotesize")
    c.text(f(1.0, g(lin)(1.0) - 0.15), "linear, slope 1", pos="below right", size="footnotesize", color=DRAG)
    c.text(f(0.75, g(quad)(0.75) + 0.1), "quadratic, slope 2", pos="above left", size="footnotesize", color=DRAG)
