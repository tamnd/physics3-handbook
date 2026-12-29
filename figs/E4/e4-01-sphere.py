"""E4, Chapter 1, fig:bnd-sphere. A charge near an insulated sphere, and the force on it.

Units with a = 1 and q/(4 pi eps0) = 1. (a) The neutral sphere with q = 1 at d = 2.5 on the x axis, the images -0.4 at
x = 0.4 and +0.4 at the centre (eq:bnd-sphere-image); the sphere is at the potential 0.4 (asserted at 12 points to
1e-12). Equipotentials 0.3, 0.5, 0.7, 1.0, 1.6 and 3 outside the sphere. (b) The force on q in units of
q^2/(4 pi eps0 a^2) against d/a from 1.5 to 5: grounded -d/(d^2 - 1)^2 (eq:bnd-sphere-force), neutral
(eq:bnd-neutral-force) and charged with Q = q, F = (Q + q a/d)/d^2 - d/(d^2 - 1)^2. The charged sphere has zero force
at the golden ratio d/a = 1.618 (asserted, dot).
"""

import math

import numpy as np

from _e4_01 import keep, pot
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

D = 2.5
CH = [(1.0, D, 0.0), (-1 / D, 1 / D, 0.0), (1 / D, 0.0, 0.0)]
for t in np.linspace(0, math.pi, 12):
    assert abs(pot(CH, math.cos(t), math.sin(t)) - 0.4) < 1e-12


def grounded(x):
    return -x / (x * x - 1) ** 2


def neutral(x):
    return -(2 * x * x - 1) / (x ** 3 * (x * x - 1) ** 2)


def charged(x, big=1.0):
    return (big + 1 / x) / x ** 2 + grounded(x)


GOLD = (1 + math.sqrt(5)) / 2
assert abs(charged(GOLD)) < 1e-12
assert abs(neutral(D) - (grounded(D) + 0.4 / D ** 2)) < 1e-12

BOX = (-2.0, 4.2, -2.4, 2.4)


def outside(x, y):
    return x * x + y * y > 1.0


ALT = ("(a) A light disc, the sphere, with a charge q to its right at two and a half radii. Inside the disc two "
       "open circles mark the images: a negative one between the centre and the charge, and a positive one at the "
       "centre. Small closed equipotentials ring the charge; larger ones bend round the disc, and the outer ones "
       "enclose both. (b) Three curves of the force against the distance from 1.5 to 5 radii: the grounded and "
       "the neutral sphere are negative everywhere, the grounded one more so, and both rise toward zero far away. "
       "The curve for the charged sphere starts negative, crosses zero at a dot at 1.618 and stays above zero.")


@figure("e4-01-sphere", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def sphere(a, b):
    a.view(*BOX)
    for lev in (0.3, 0.5, 0.7, 1.0, 1.6, 3.0):
        for p in keep(ph.contour(lambda x, y: pot(CH, x, y), BOX, lev, n=240), outside):
            a.path(p, color="ink", width=style.VECTOR)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.85))
    ph.charge(a, (D, 0.0), 1, r=0.15, label="q")
    a.point((1 / D, 0.0), "-", pos="above", hollow=True, color="muted")
    a.point((0.0, 0.0), "+", pos="below", hollow=True, color="muted")
    a.caption = "a neutral sphere"

    f = ph.Frame(b, (1.5, 5.0), (-1.0, 0.2), box=(0, 0, 2.4, 1.8))
    f.axes("d/a", "F/F_0", "", "", xticks=[1.5, 2, 3, 4, 5], yticks=[-1, -0.5, 0],
           grid=False, xat=-1.0)
    b.segment(f(1.5, 0), f(5.0, 0), color="light", width=style.GRID)
    f.curve(grounded, color="ink", width=style.CURVE)
    f.curve(neutral, color="ink", dash="dashed")
    f.curve(charged, color="accent")
    f.point(GOLD, 0.0, color="accent")
    b.caption = "the force on the charge"
