"""F4, Chapter 13, fig:var-exr-soap. Two catenoids between two rings, seen from the side.

Drawn in centimetres. Two rings of radius R = 5.0 cm on one axis, 6.0 cm apart, drawn as narrow ellipses (half
width 0.7 cm, as seen a little from the side). The two solutions of a cosh(3/a) = 5: a = 3.725 cm (the wide catenoid,
accent, the least area, 175.0 cm^2) and a = 1.759 cm (the thin waist, dashed, 180.2 cm^2). The neck radius of each
is a, marked from the axis (dash-dot) upward for the thin one and downward for the wide one.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

RR, X0 = 5.0, 3.0


def solve(lo, hi):
    f = lambda a: a * math.cosh(X0 / a) - RR  # noqa: E731
    for _ in range(200):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
    return 0.5 * (lo + hi)


A_WIDE, A_THIN = solve(2.5, 5.0), solve(1.0, 2.5)


def surface(a):
    return math.pi * a * (2 * X0 + a * math.sinh(2 * X0 / a))


assert (round(A_WIDE, 3), round(A_THIN, 3)) == (3.725, 1.759)
assert (round(surface(A_WIDE), 1), round(surface(A_THIN), 1)) == (175.0, 180.2)

ALT = ("Seen from the side, two upright rings 6.0 centimetres apart on a common axis, drawn as narrow ellipses of "
       "radius 5.0 centimetres. Between them, two soap films in the shape of a waist: a wide one whose narrowest "
       "radius, at the middle, is 3.73 centimetres, and a thin dashed one with a narrowest radius of 1.76 "
       "centimetres.")


@figure("f4-13-exr-soap", size=(WIDE, 2.6), alt=ALT)
def soap(c):
    xs = np.linspace(-X0, X0, 200)
    c.path([(-X0 - 1.2, 0), (X0 + 1.2, 0)], color="muted", width=style.CONSTR, dash="dash dot")
    for a, col, dash in ((A_WIDE, "accent", "solid"), (A_THIN, "ink", "dashed")):
        ys = a * np.cosh(xs / a)
        for sgn in (1, -1):
            c.path(np.stack([xs, sgn * ys], axis=1), color=col, dash=dash, width=style.CURVE)
    t = np.linspace(0, 2 * math.pi, 145)
    for x in (-X0, X0):
        c.path(np.stack([x + 0.7 * np.cos(t), RR * np.sin(t)], axis=1), color="ink", width=style.CURVE, closed=True)
    ph.dimension(c, (0, 0), (0, A_THIN), f"{A_THIN:.2f}\\,\\mathrm{{cm}}", offset=0.0)
    ph.dimension(c, (0, 0), (0, -A_WIDE), None, offset=0.0)
    c.label((0, -1.0), f"{A_WIDE:.2f}\\,\\mathrm{{cm}}", pos="right", gap=3)
    ph.dimension(c, (-X0, -RR), (X0, -RR), "6.0\\,\\mathrm{cm}", offset=-0.7)
    ph.dimension(c, (-X0, 0), (-X0, RR), "5.0\\,\\mathrm{cm}", offset=1.4)
