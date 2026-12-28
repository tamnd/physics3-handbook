"""F4, Chapter 13, fig:var-exr-clock. Huygens's clock: a pendulum of length 4R between two cycloid cheeks.

Drawn with R = 1. The pivot at the origin; the right cheek is the cycloid x = R (p - sin p), y = -R (1 - cos p) for
p from 0 to pi, from the pivot (where it runs straight down) to (pi R, -2R); the left cheek is its mirror image.
The thread of length 4R wraps round the right cheek from the pivot to the point C(p) with p = 1.6, then runs
straight along the tangent for 4R cos(p/2): the bob is at (R (p + sin p), -R (3 + cos p)) = (2.600, -2.971). As the
bob swings it moves on the cycloid x = R (q + sin q), y = -R (3 + cos q), q from -pi to pi (dashed), of the same
size, lowest at (0, -4R). The thread at rest is drawn faint.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

R, P = 1.0, 1.6


def cheek(p):
    return np.stack([R * (p - np.sin(p)), -R * (1 - np.cos(p))], axis=1)


C = cheek(np.array([P]))[0]
TAN = np.array([math.sin(P / 2), -math.cos(P / 2)])
BOB = C + 4 * R * math.cos(P / 2) * TAN
assert np.allclose(BOB, (R * (P + math.sin(P)), -R * (3 + math.cos(P))))
ps = np.linspace(0, P, 100)
assert abs(float(np.sum(np.hypot(*np.diff(cheek(ps), axis=0).T))) + 4 * R * math.cos(P / 2) - 4 * R) < 1e-3

ALT = ("Two curved cheeks hang from a beam on either side of a pivot, each a half arch of a cycloid that leaves "
       "the pivot going straight down and curves outward. A pendulum thread of length 4 R hangs from the pivot. "
       "It is drawn swung to the right: it lies along the right cheek for a stretch, then runs straight to the "
       "bob. A dashed cycloid of the same size, lowest straight below the pivot at the depth 4 R, is the path of "
       "the bob. A faint line shows the thread at rest.")


@figure("f4-13-exr-clock", size=(3.1, 2.3), alt=ALT)
def clock(c):
    ph.ceiling(c, -math.pi * R - 0.3, math.pi * R + 0.3, 0.0)
    full = cheek(np.linspace(0, math.pi, 120))
    for s in (1, -1):
        side = full * np.array([s, 1])
        c.path(list(side) + [(s * math.pi * R, 0.0)], color="ink", width=style.CTRL, closed=True,
               fill=tint("ink", 0.85))
    q = np.linspace(-math.pi, math.pi, 200)
    c.path(np.stack([R * (q + np.sin(q)), -R * (3 + np.cos(q))], axis=1), color="muted", width=style.CTRL,
           dash="dashed")
    c.path([(0, 0), (0, -4 * R)], color="light", width=style.CTRL)
    c.label((0, -2.6 * R), "4R", pos="left", gap=3)
    c.path(list(cheek(ps)) + [BOB], color="accent", width=style.CURVE)
    ph.ball(c, BOB, 0.17 * R, color="accent", fill="accent", k=0.55)
    c.point((0, 0), r=2.0)
