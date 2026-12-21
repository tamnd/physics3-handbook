"""E1, Chapter 4, fig:pot-rod-map. The equipotentials and the field lines of a charged rod: confocal ellipses and
hyperbolas.

The rod of ex:efl-rod and ex:pot-rod: L = 20 cm, Q = 10 nC, lambda = 50 nC/m, along x from -10 cm to 10 cm. Its
potential is V = k lambda ln((r1 + r2 + L)/(r1 + r2 - L)), with r1 and r2 the distances from the two ends, so V is
constant where r1 + r2 is constant: the equipotentials are ellipses with their foci at the ends of the rod. In the
elliptic coordinates x = c cosh(mu) cos(nu), y = c sinh(mu) sin(nu), c = L/2, the ellipses are mu = constant, and the
curves nu = constant, the confocal hyperbolas, cross them at right angles: they are the field lines. They
start at equal steps of charge along the rod: the foot of the line nu is at x = c cos(nu), the feet are 2.5 cm apart,
and the flux between two neighbouring lines comes from the charge on the rod between their feet. The levels are in kV;
the point P on the bisector at 5.0 cm has V = 1.30 kV, and the slope there gives the field 1.6e4 V/m of eq:efl-rod.
"""

import math

import numpy as np
from _e1_04 import K

from phb.figlib import FULL, figure, style

L, Q = 20.0, 10e-9                       # cm, C
C = L / 2
KL = K * Q / (L / 100) / 1000             # k lambda in kV, 0.4494
BOX = (-24.0, 24.0, -13.0, 13.0)


def V(x, y):
    r1, r2 = math.hypot(x + C, y), math.hypot(x - C, y)
    return KL * math.log((r1 + r2 + L) / (r1 + r2 - L))


def mu_of(v):
    """The ellipse of the level v: (r1 + r2)/L = cosh(mu), and V = k lambda ln((cosh mu + 1)/(cosh mu - 1))."""
    t = math.exp(v / KL)
    return math.acosh((t + 1) / (t - 1))


# the direct sum over the rod agrees with the closed form
xs = (np.arange(4000) + 0.5) / 4000 * L - C
assert abs(sum(KL * (L / 4000) / math.hypot(0 - x, 5.0) for x in xs) - V(0, 5.0)) < 1e-6
assert round(V(0, 5.0), 2) == 1.30
E_P = -(V(0, 5.0 + 1e-5) - V(0, 5.0 - 1e-5)) / 2e-5 * 1e5       # kV/cm -> V/m
assert abs(E_P - K * Q / (0.05 * math.sqrt(0.05**2 + 0.1**2))) < 1 and round(E_P / 1e4, 1) == 1.6
LEVELS = [0.4, 0.6, 0.8, 1.0, 1.3, 1.8, 2.5]
for v in LEVELS:                          # each ellipse is a level of V
    m = mu_of(v)
    assert abs(V(C * math.cosh(m) * math.cos(0.7), C * math.sinh(m) * math.sin(0.7)) - v) < 1e-9

ALT = ("A charged rod lies along the middle of the picture. Dashed ellipses surround it, each with its two foci at the "
       "ends of the rod: close to the rod they are thin and long, and farther out they become rounder. Solid field "
       "lines start on the rod and go outward as hyperbolas, crossing each ellipse at a right angle; the lines from "
       "the ends go straight out along the line of the rod. A point P on the perpendicular bisector, 5 cm from the "
       "rod, is marked with 1.30 kV.")


@figure("e1-04-rod-map", size=(FULL, 2.9), alt=ALT)
def rod_map(c):
    c.view(*BOX)
    t = np.linspace(0, 2 * math.pi, 361)
    for v in LEVELS:
        m = mu_of(v)
        pts = np.stack([C * math.cosh(m) * np.cos(t), C * math.sinh(m) * np.sin(t)], 1)
        c.path(pts, color="ink" if v == 1.3 else "muted", width=style.CTRL, dash="dashed")
        if v in (0.4, 0.6, 1.0, 2.5):
            lab = f"{v:.1f}"
            c.label((C * math.cosh(m), 0.0), lab + r"\ \mathrm{kV}" if v == 0.4 else lab, pos="above right",
                    size="scriptsize", color="mutedtext", halo=True)
    mu = np.linspace(0, 3.0, 300)
    # the lines start at equal steps of charge: the line nu leaves the rod at x = c cos(nu), and the charge between
    # two lines is lambda times the length of rod between their feet, so the feet are evenly spaced along the rod
    feet = [math.acos(k / 4 - 1) for k in range(9)]               # nu from pi to 0, the two ends included
    for nu in feet + [-n for n in feet[1:-1]]:
        pts = np.stack([C * np.cosh(mu) * math.cos(nu), C * np.sinh(mu) * math.sin(nu)], 1)
        inside = (np.abs(pts[:, 0]) <= BOX[1]) & (np.abs(pts[:, 1]) <= BOX[3])
        pts = pts[inside]
        c.path(pts, color="ink", width=style.VECTOR)
        i = int(len(pts) * 0.45)
        c.path([pts[i - 1], pts[i + 1]], color="ink", width=style.VECTOR, arrow="->")
    c.path([(-C, 0), (C, 0)], color="accent", width=2.6)
    c.point((0, 5.0), color="ink")
    c.label((0, 5.0), r"P,\ 1.30\ \mathrm{kV}", pos="above right", size="footnotesize", halo=True)
