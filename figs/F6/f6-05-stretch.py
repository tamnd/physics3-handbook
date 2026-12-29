"""F6, Chapter 5, fig:mcm-stretch. The stretch move of Goodman and Weare.

(a) An ensemble of walkers (dots) in a long, tilted valley. To move the walker x_k, pick another walker x_j and propose
a point on the line through both, y = x_j + z (x_k - x_j). With a = 2 the factor z lies between 1/2 and 2: the thick
part of the line. The move uses no step size, and the line follows the shape of the ensemble. (b) The density of z,
g(z) proportional to 1/sqrt z on [1/a, a], here for a = 2. It gives g(1/z) = z g(z), the property that makes the move
satisfy detailed balance with the factor z^(d-1).
"""
import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = 2.0
NORM = 1 / (2 * (math.sqrt(A) - 1 / math.sqrt(A)))


def g(z):
    return NORM / math.sqrt(z) if 1 / A <= z <= A else 0.0


assert abs(NORM * (2 * math.sqrt(A) - 2 / math.sqrt(A)) - 1) < 1e-12
assert all(abs(g(1 / z) - z * g(z)) < 1e-12 for z in (0.6, 1.0, 1.5, 1.9))

ALT = ("Two parts. (a) About twenty dots scattered along a long tilted dashed oval. Two of them are labelled x_j "
       "and x_k. A line runs from x_j through x_k and beyond; the part of it from halfway between them to twice as "
       "far as x_k is drawn thick, and a hollow dot y sits on it past x_k. (b) A curve of the density g(z) against "
       "z from 0 to 2.5, falling from 0.85 at z = 0.5 to 0.43 at z = 2 and zero outside.")


@figure("f6-05-stretch", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def stretch(a, b):
    rng = np.random.default_rng(5)
    t = np.deg2rad(28)
    rot = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    w = (rng.normal(size=(20, 2)) * (0.8, 0.13)) @ rot.T + (1.2, 0.8)
    th = np.linspace(0, 2 * math.pi, 121)
    a.path((np.c_[1.6 * np.cos(th), 0.26 * np.sin(th)] @ rot.T) + (1.2, 0.8), color="muted", width=style.CTRL,
           dash="dashed")
    xj, xk = np.array([0.45, 0.42]), np.array([1.15, 0.79])
    for p in w:
        a.point(p, r=1.3, color="muted")
    lo, hi = xj + 0.5 * (xk - xj), xj + 2.0 * (xk - xj)
    a.segment(xj - 0.3 * (xk - xj), xj + 2.4 * (xk - xj), color="ink", width=style.GRID)
    a.segment(lo, hi, color="accent", width=style.CURVE)
    a.point(xj, "x_j", pos="above left", r=1.8)
    a.point(xk, "x_k", pos="above left", r=1.8)
    a.point(xj + 1.6 * (xk - xj), "y", pos="below right", r=1.8, color="accent", hollow=True)
    a.caption = "the move"
    f = ph.Frame(b, (0, 2.5), (0, 1), box=(0, 0, 2.3, 1.6))
    f.axes("z", "g(z)", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 0.5, 1], grid=False, over=0.1)
    f.curve(g, 1 / A, A, color="accent")
    for z in (1 / A, A):
        b.segment(f(z, 0), f(z, g(z)), color="accent", width=style.CTRL, dash="dashed")
    b.caption = "the density of $z$, $a = 2$"
