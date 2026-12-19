"""E1, Chapter 3, exr:gau-thick-shell. A thick shell of uniform charge, inner radius a = 0.10 m and outer radius
b = 0.20 m, total charge Q = 14 nC (cross-section). The three points P1, P2 and P3 are at r = 0.05 m, 0.15 m and
0.30 m. The charge inside the sphere through P2, summed over thin shells, is 4.75 nC (assert), the value that the
answer uses."""

import math

import numpy as np

from phb.figlib import figure, style, tint

A, B, Q = 0.10, 0.20, 14e-9
RHO = Q / (4 / 3 * math.pi * (B**3 - A**3))
RS = np.linspace(A, 0.15, 20001)
QIN = float(np.trapezoid(4 * math.pi * RS**2 * RHO, RS))
assert abs(QIN - 4.75e-9) < 1e-12

ALT = ("The cross-section of a thick spherical shell of charge with inner radius a and outer radius b. Point P1 is "
       "in the empty middle, point P2 is inside the charged material, and point P3 is outside the shell.")

POINTS = (("P_1", 0.05, 20), ("P_2", 0.15, 120), ("P_3", 0.30, 35))


@figure("e1-03-exr-thick-shell", size=(2.9, 2.5), alt=ALT)
def shell(c):
    c.circle((0, 0), B, color="accent", width=style.VECTOR, fill=tint("accent", 0.75))
    c.circle((0, 0), A, color="accent", width=style.VECTOR, fill="white")
    c.point((0, 0), color="ink", r=1.4)
    ea = (A * math.cos(math.radians(160)), A * math.sin(math.radians(160)))
    c.path([(0, 0), ea], color="ink", width=style.CTRL)
    c.label((ea[0] / 2, ea[1] / 2), "a", pos="above")
    c.path([(0, 0), (0, -B)], color="ink", width=style.CTRL)
    c.label((0, -0.17), "b", pos="right")
    for name, r, deg in POINTS:
        p = (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
        c.point(p, color="ink", r=2.0)
        c.label(p, name, pos="above", gap=3, halo=True)
    c.label((0.105, -0.105), "Q", pos="center", color="accent")
