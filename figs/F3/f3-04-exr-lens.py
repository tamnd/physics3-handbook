"""F3, Chapter 4, fig:mul-exr-lens. The lens between v = u^2 and v = u, cut into strips both ways (exr:mul-swap-order).

Axes u and v from 0 to 1.05 at equal scales. The curves v = u^2 and v = u (solid) bound the lens for 0 <= u <= 1
(grey). A vertical strip at u = 0.6 runs from v = u^2 = 0.36 to v = u = 0.6 (solid outline), and a horizontal strip at
v = 0.3 from u = v = 0.3 to u = sqrt(v) = 0.548 (dashed outline): the limits of the two orders of integration. The
area is 1/6 = 0.1667 in both orders and the centroid is (0.5, 0.4), the accent dot (Gauss-Legendre quadrature in both
orders, asserted).
"""

import math

import numpy as np
from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

XG, WG = np.polynomial.legendre.leggauss(48)    # Gauss-Legendre nodes and weights on [-1, 1]


def quad(f, a, b):
    """The integral of f from a to b by Gauss-Legendre quadrature of 48 points."""
    x = (a + b) / 2 + (b - a) / 2 * XG
    return (b - a) / 2 * float(np.dot(WG, [f(t) for t in x]))


def dbl(f, a, b, lo, hi):
    """The integral of f(y, x) for y from lo(x) to hi(x) and x from a to b."""
    return quad(lambda x: quad(lambda y: f(y, x), lo(x), hi(x)), a, b)


# dv du from v = u^2 to u; du dv from u = v to sqrt(v), with v = s^2 (dv = 2s ds) to keep the integrand smooth
AREA_V = dbl(lambda v, u: 1.0, 0, 1, lambda u: u * u, lambda u: u)
AREA_H = dbl(lambda u, s: 2 * s, 0, 1, lambda s: s * s, lambda s: s)
UC = dbl(lambda v, u: u, 0, 1, lambda u: u * u, lambda u: u) / AREA_V
VC = dbl(lambda u, s: s * s * 2 * s, 0, 1, lambda s: s * s, lambda s: s) / AREA_H
assert abs(AREA_V - 1 / 6) < 1e-10 and abs(AREA_H - 1 / 6) < 1e-10 and round(AREA_V, 4) == 0.1667
assert abs(UC - 0.5) < 1e-10 and abs(VC - 0.4) < 1e-10
U0, V0, DS = 0.6, 0.3, 0.035                     # the strips and their half width
assert round(U0 ** 2, 2) == 0.36 and round(math.sqrt(V0), 3) == 0.548

ALT = ("Axes u and v from 0 to 1. A straight line v = u and a parabola v = u squared both run from the origin to "
       "the point (1, 1); the lens between them is grey. A narrow vertical strip at u = 0.6 reaches from the parabola "
       "at v = 0.36 up to the line at v = 0.6, drawn with a solid outline. A narrow horizontal strip at v = 0.3 "
       "reaches from the line at u = 0.3 to the parabola at u = 0.548, drawn with a dashed outline. An accent dot "
       "marks the centroid at (0.5, 0.4).")


@figure("f3-04-exr-lens", size=(3.0, 2.75), alt=ALT)
def lens(c):
    f = ph.Frame(c, (0, 1.05), (0, 1.05), box=(0, 0, 3.0, 3.0))
    f.axes("u", "v", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], xticklabels=["0", "0.5", "1"],
           yticklabels=["0", "0.5", "1"], over=0.3)
    us = np.linspace(0, 1, 201)
    c.region(np.vstack([f.pts(us, us), f.pts(us[::-1], us[::-1] ** 2)]), color="ink", k=0.82)
    f.curve(lambda u: u, 0, 1.05, color="ink", width=style.CURVE)
    f.curve(lambda u: u * u, 0, math.sqrt(1.05), color="ink", width=style.CURVE)
    c.label(f(0.9, 0.9), "v = u", pos="above left", gap=3)
    c.label(f(0.88, 0.88 ** 2), "v = u^2", pos="below right", gap=3)
    c.polygon([f(U0 - DS, U0 ** 2), f(U0 + DS, U0 ** 2), f(U0 + DS, U0), f(U0 - DS, U0)],
              fill=tint("ink", 0.6), width=style.VECTOR)
    c.polygon([f(V0, V0 - DS), f(math.sqrt(V0), V0 - DS), f(math.sqrt(V0), V0 + DS), f(V0, V0 + DS)],
              fill=tint("ink", 0.6), width=style.VECTOR, dash="dashed")
    f.point(UC, VC, color="accent", r=2.2)
