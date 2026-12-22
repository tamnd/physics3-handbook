"""F3, Chapter 8, fig:ith-ball-field. The field of a uniformly charged ball, and its divergence.

The ball of @ex:ith-ball has the radius R = 0.10 m and the charge Q = 5.0 nC spread evenly through it, with
eps0 = 8.8541878188e-12 F/m. By Gauss's law in integral form, E = Q r/(4 pi eps0 R^3) inside the ball (a straight
line) and E = Q/(4 pi eps0 r^2) outside it; the curve is drawn solid from r = 0 to 0.30 m. The dots mark the three
values of the example, 2247 N/C at r = 0.050 m, 4494 N/C at the surface (the largest value, accent) and 1123 N/C at
r = 0.20 m (asserted to the unit). The two formulas agree at r = R (asserted). The dashed line, on the axis at the
right, is the divergence of E in units of rho_q/eps0: 1 inside and 0 outside. It is computed by central differences of
r^2 E, (1/r^2) d(r^2 E)/dr, and divided by rho_q/eps0 = 1.348e5 V/m^2 (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

EPS0 = 8.8541878188e-12
Q, R = 5.0e-9, 0.10
K = 1 / (4 * math.pi * EPS0)
RHO = Q / (4 / 3 * math.pi * R ** 3)


def field(r):
    """The size of the field at the distance r from the centre, in N/C."""
    return K * Q * r / R ** 3 if r <= R else K * Q / r ** 2


def div(r, h=1e-6):
    """The divergence of the radial field, (1/r^2) d(r^2 E)/dr, by central differences, in V/m^2."""
    return ((r + h) ** 2 * field(r + h) - (r - h) ** 2 * field(r - h)) / (2 * h * r ** 2)


E1, ER, E2 = field(0.050), field(R), field(0.20)
assert (round(E1), round(ER), round(E2)) == (2247, 4494, 1123)
assert abs(K * Q * R / R ** 3 - K * Q / R ** 2) < 1e-9
assert round(RHO, 9) == 1.194e-6 and round(RHO / EPS0, -2) == 1.348e5
for r in (0.02, 0.05, 0.08):
    assert abs(div(r) / (RHO / EPS0) - 1) < 1e-6
for r in (0.12, 0.2, 0.28):
    assert abs(div(r) / (RHO / EPS0)) < 1e-6
assert max(field(r) for r in np.linspace(0, 0.3, 3001)) == ER

ALT = ("A graph of the size of the electric field E in newtons per coulomb against the distance r from the centre "
       "of a charged ball, from 0 to 0.30 metres. The solid curve rises in a straight line from 0 at the centre to "
       "its largest value, 4494, at the surface r = 0.10 metres (an accent dot), and then falls as 1 over r squared. "
       "Dots mark 2247 at 0.050 metres and 1123 at 0.20 metres. A dashed line on a second scale at the right is the "
       "divergence of E in units of rho over epsilon zero: it is 1 inside the ball, drops at r = 0.10, and is 0 "
       "outside.")

YMAX, DSC = 5000.0, 3500.0                  # the top of the E axis, and the E level that stands for divergence 1


@figure("f3-08-ball-field", size=(4.2, 2.45), alt=ALT)
def ball_field(c):
    f = ph.Frame(c, (0, 0.30), (0, YMAX), box=(0, 0, 6.4, 3.4))
    f.axes("r", "E", "m", "N/C", xticks=[0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30],
           xticklabels=["0", "0.05", "0.10", "0.15", "0.20", "0.25", "0.30"],
           yticks=[0, 1000, 2000, 3000, 4000, 5000], over=0.3)
    # the divergence, on its own axis at the right
    x1 = f(0.30, 0)[0]
    c.path([f(0.30, 0), f(0.30, YMAX) + (0, 0.3)], color="ink", width=style.AXIS, arrow="->")
    for d in (0.5, 1.0):
        c.tick(f(0.30, d * DSC), (1, 0))
        c.label(f(0.30, d * DSC), f"{d:.1f}", pos="right", size="footnotesize", gap=2.6, tick=True)
    c.label(f(0.30, YMAX) + (0, 0.3), r"\nabla\cdot\mathbf{E}\,/\,(\rho_q/\varepsilon_0)", pos="above left", gap=2)
    rs = np.linspace(0.0005, 0.2995, 600)
    dv = np.array([div(r) for r in rs]) / (RHO / EPS0)
    inner = rs < R
    c.path(f.pts(np.r_[0, rs[inner], R], np.r_[1, dv[inner], 1] * DSC), color="ink", width=style.VECTOR,
           dash="dashed")
    c.path([f(R, DSC), f(R, 0)], color="ink", width=style.VECTOR, dash="dashed")
    c.path(f.pts(np.r_[R, rs[~inner]], np.r_[0, dv[~inner]] * DSC), color="ink", width=style.VECTOR,
           dash="dashed")
    # the field
    f.curve(field, 0, 0.30, color="ink", width=style.CURVE, n=600)
    f.point(0.050, E1, r=2.2)
    f.point(0.20, E2, r=2.2)
    f.point(R, ER, color="accent", r=2.4)
    c.label(f(0.050, E1), f"{E1:.0f}", pos="above left", size="footnotesize", gap=3)
    c.label(f(0.20, E2), f"{E2:.0f}", pos="above right", size="footnotesize", gap=3)
    c.label(f(R, ER), rf"{ER:.0f}\,\mathrm{{N/C}}", pos="above right", color="accent", gap=3)
    c.label(f(0.03, DSC), r"\nabla\cdot\mathbf{E}", pos="above", size="footnotesize", gap=3)
    c.label(f(R, 0), "R", pos="above right", size="footnotesize", gap=3)
    assert x1 > 0
