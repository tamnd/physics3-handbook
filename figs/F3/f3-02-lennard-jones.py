"""F3, Chapter 2, fig:ser-lennard-jones. The Lennard-Jones well and its parabola (ex:ser-argon-spring).

U/U0 = 4[(1/s)^12 - (1/s)^6] against s = r/sigma from 0.95 to 2.5, cut at U/U0 = 1 (solid). Its minimum is at s0 =
2^(1/6) = 1.1225, where U = -U0, and its curvature there is 72/2^(1/3) = 57.1 U0/sigma^2 (asserted, by a difference
too); the parabola -1 + 57.1(s - s0)^2/2 is dashed. For argon, U0 = 1.66e-21 J (120 K times k_B), sigma = 0.34 nm and
the reduced mass 3.32e-26 kg give r0 = 0.382 nm, k = 0.82 N/m, omega = 5.0e12 rad/s, and the zero-point energy
hbar omega/2 = 2.6e-22 J = 0.16 U0 (asserted). The accent line at -1 + 0.16 runs between the two points where the well
reaches that energy; the grey shading below it shows the steep inner wall and the wide outer side.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

HBAR, KB = 1.054571817e-34, 1.380649e-23
U0, SIGMA, MU = 1.66e-21, 0.34e-9, 3.32e-26          # J, m, kg: argon [rahman1964]
S0 = 2 ** (1 / 6)
CURV = 72 / 2 ** (1 / 3)                             # U''(r0) in units of U0/sigma^2


def lj(s):
    return 4 * (s ** -12 - s ** -6)


def parabola(s):
    return -1 + 0.5 * CURV * (s - S0) ** 2


def root(f, a, b):
    """The zero of f between a and b, by bisection."""
    fa = f(a)
    for _ in range(80):
        m = 0.5 * (a + b)
        if (f(m) > 0) == (fa > 0):
            a, fa = m, f(m)
        else:
            b = m
    return 0.5 * (a + b)


k = CURV * U0 / SIGMA ** 2
OMEGA = math.sqrt(k / MU)
ZP = 0.5 * HBAR * OMEGA / U0                         # the zero-point energy in units of U0
d2 = (lj(S0 + 1e-4) - 2 * lj(S0) + lj(S0 - 1e-4)) / 1e-8
assert round(S0, 4) == 1.1225 and abs(lj(S0) + 1) < 1e-12 and abs(d2 - CURV) < 1e-3
assert round(CURV, 1) == 57.1 and round(CURV, 2) == 57.15 and round(U0 / KB) == 120
assert round(S0 * SIGMA * 1e9, 3) == 0.382 and round(k, 2) == 0.82 and round(OMEGA / 1e12, 1) == 5.0
assert round(0.5 * HBAR * OMEGA / 1e-22, 1) == 2.6 and round(ZP, 2) == 0.16
LEVEL = -1 + 0.16
S_IN = root(lambda s: lj(s) - LEVEL, 1.0, S0)        # the inner and outer points of the well at that energy
S_OUT = root(lambda s: lj(s) - LEVEL, S0, 2.0)
assert (S_OUT - S0) > 1.5 * (S0 - S_IN)              # the well is wider outside
S_TOP = root(lambda s: lj(s) - 1.0, 0.95, 1.0)       # where the curve leaves the frame at U = U0
P_LO, P_HI = S0 - math.sqrt(4 / CURV), S0 + math.sqrt(4 / CURV)

ALT = ("A graph of U over U0 against r over sigma from 0.95 to 2.5. The solid curve comes down steeply from the top "
       "near r over sigma = 0.97, crosses zero at 1, reaches its lowest point, minus 1, at 2 to the power one sixth, "
       "1.12, and then rises slowly toward zero on the right. A dashed parabola touches the curve at the bottom and "
       "rises symmetrically on both sides. A short horizontal line in the accent colour at minus 0.84, the lowest "
       "quantum energy of an argon pair, 0.16 U0 above the bottom, runs from the inner wall to the outer wall of the "
       "well; the grey region below it, inside the well, reaches farther to the right of the minimum than to "
       "its left.")


@figure("f3-02-lennard-jones", size=(4.4, 2.6), alt=ALT)
def well(c):
    f = ph.Frame(c, (0.9, 2.6), (-1.2, 1.0), box=(0, 0, 4.4, 2.4))
    f.axes("r/\\sigma", "U/U_0", xticks=[1.0, 1.5, 2.0, 2.5], yticks=[-1.0, -0.5, 0.0, 0.5, 1.0], over=0.25)
    c.segment(f(0.9, 0), f(2.6, 0), color="muted", width=style.CONSTR)
    s = np.linspace(S_IN, S_OUT, 121)
    c.region(np.vstack([f.pts(s, lj(s)), [f(S_OUT, LEVEL), f(S_IN, LEVEL)]]), color="ink", k=0.78)
    f.curve(parabola, max(P_LO, 0.95), P_HI, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lj, S_TOP, 2.5, color="ink", width=style.CURVE, n=400)
    c.segment(f(S_IN, LEVEL), f(S_OUT, LEVEL), color="accent", width=style.CURVE)
    c.label(f(S_OUT, LEVEL) + (0.12, 0), "\\tfrac{1}{2}\\hbar\\omega = 0.16\\,U_0", pos="right", color="accent", gap=2)
    c.point(f(S0, -1.0), r=1.8)
    c.label(f(S0, -1.0), "r_0", pos="below", gap=3)
    c.text(f(P_HI, 1.0), "parabola", pos="right", size="footnotesize", gap=3)
    c.text(f(2.05, lj(2.05)), "Lennard-Jones", pos="below", size="footnotesize", gap=4)
