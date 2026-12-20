"""M1, Chapter 12, fig:law-of-areas-any-force. Equal areas in equal times hold for every central force.

(a) The inverse-square force: an ellipse with e = 0.6 with the centre of force at a focus. (b) The force of a
spring, F = -k r: the orbit x = A cos(w t), y = B sin(w t) is an ellipse with the centre of force at its centre. In
each panel the dots are at equal steps of time (one sixteenth of the period) and two sectors of two steps each are
shaded. The program checks that the areas of the two sectors agree to 0.5 % in each panel.
"""

import math

import numpy as np
from _m1_12 import ellipse, position, sector

from phb.figlib import FULL, figure, style

A, E = 1.0, 0.6
SA, SB = 1.0, 0.55


def area(poly):
    x, y = np.asarray(poly).T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def spring(f):
    return np.array([SA * math.cos(2 * math.pi * f), SB * math.sin(2 * math.pi * f)])


def spring_sector(f0, f1, n=80):
    return np.array([[0.0, 0.0]] + [list(spring(f0 + (f1 - f0) * i / (n - 1))) for i in range(n)])


K1, K2 = sector(A, E, -1 / 16, 1 / 16, 200), sector(A, E, 0.5 - 1 / 16, 0.5 + 1 / 16, 200)
P1, P2 = spring_sector(-1 / 16, 1 / 16), spring_sector(0.25 - 1 / 16, 0.25 + 1 / 16)
assert abs(area(K1) / area(K2) - 1) < 0.005 and abs(area(P1) / area(P2) - 1) < 0.005

ALT = ("Two orbits with dots at equal steps of time. Left: an ellipse with the centre of force at a focus near the "
       "right end; two shaded slices from the focus have the same area. Right: an ellipse with the centre of force at "
       "its centre, the orbit of a body on a spring; two shaded slices from the centre also have the same area.")


@figure("m1-12-law-of-areas-any-force", size=(FULL, 2.0), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def any_force(pa, pb):
    pa.view(-1.7, 0.55, -0.9, 0.9)
    for s in (K1, K2):
        pa.region(s, color="accent", k=0.65, edge="accent")
    pa.path(ellipse(A, E), color="accent", width=style.CURVE)
    for k in range(16):
        pa.point(position(A, E, k / 16), r=1.4)
    pa.point((0, 0), r=2.6)
    pa.label((-0.02, -0.13), r"F \propto 1/r^2", pos="below left", size="footnotesize")
    pa.caption = "gravity: centre of force at a focus"

    pb.view(-1.2, 1.2, -0.9, 0.9)
    for s in (P1, P2):
        pb.region(s, color="accent", k=0.65, edge="accent")
    th = np.linspace(0, 1, 200)
    pb.path(np.array([spring(f) for f in th]), color="accent", width=style.CURVE, closed=True)
    for k in range(16):
        pb.point(spring(k / 16), r=1.4)
    pb.point((0, 0), r=2.6)
    pb.label((0, 0), r"F \propto r", pos="below left", size="footnotesize")
    pb.caption = "spring: centre of force at the centre"
