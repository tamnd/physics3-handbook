"""F5, Chapter 3, fig:rts-well. The levels of a finite square well as the crossings of a circle with tan and cot.

An electron in a well 1.00 nm wide and 2.00 eV deep: z0 = a sqrt(2 m V0)/hbar = 3.622626 with a the half width (Z0 of
_f5_03). The circle eta = sqrt(z0^2 - xi^2) in ink. Accent: xi tan xi, the even states, on [0, pi/2) and [pi, z0].
Ink dashed: -xi cot xi, the odd states, on (pi/2, pi). Both are cut at eta = 4.2; below zero they are not drawn. The
dotted lines at pi/2, pi and 3 pi/2 are the poles. The dots are the roots of WellLevels (well_levels of _f5_03):
1.2257, 2.4127 and 3.4508.
"""

import math

from _f5_03 import WELL_XI, Z0

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TOP = 4.2
assert len(WELL_XI) == math.ceil(2 * Z0 / math.pi) == 3


def branch(fn, lo, hi, n=400):
    """The points of fn on (lo, hi) with 0 <= fn <= TOP."""
    xs, ys = [], []
    for i in range(n + 1):
        x = lo + (hi - lo) * i / n
        y = fn(x)
        if 0 <= y <= TOP:
            xs.append(x)
            ys.append(y)
    return xs, ys


def even(x):
    return x * math.tan(x)


def odd(x):
    return -x / math.tan(x) if x > 0 else 0.0


def eta(x):
    return math.sqrt(max(Z0 * Z0 - x * x, 0.0))


ALT = ("A graph of eta against xi, both from 0 to about 4. A quarter circle runs from eta = 3.62 on the vertical "
       "axis to xi = 3.62 on the horizontal axis. Dotted vertical lines stand at pi/2, pi and 3 pi/2, labelled at the "
       "top. A solid accent curve labelled xi tan xi rises from the origin and climbs steeply toward the line at "
       "pi/2. A dashed curve labelled -xi cot xi rises from zero at pi/2 and climbs steeply toward the line at pi. A "
       "second solid accent curve rises from zero at pi and climbs steeply toward the line at 3 pi/2. Three dots mark "
       "where the curves cross the circle: near xi = 1.23, 2.41 and 3.45.")


@figure("f5-03-well", size=(FULL, 2.5), aspect="auto", alt=ALT)
def well(c):
    g = ph.Frame(c, (0, 4.3), (0, 4.5), box=(0, 0, 3.8, 2.0))
    g.axes("\\xi", "\\eta", "", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2, 3, 4], grid=False)
    for k, lab in [(1, "\\pi/2"), (2, "\\pi"), (3, "3\\pi/2")]:
        x = k * math.pi / 2
        c.segment(g(x, 0), g(x, TOP), color="ink", width=style.CONSTR, dash="dotted")
        c.label(g(x, TOP), lab, pos="above")
    g.curve(eta, 0, Z0, color="ink", width=style.CURVE, n=200)
    g.curve(branch(even, 0, math.pi / 2 - 1e-6), color="accent", width=style.CURVE)
    g.curve(branch(even, math.pi, 4.3), color="accent", width=style.CURVE)
    g.curve(branch(odd, math.pi / 2 + 1e-9, math.pi - 1e-6), color="ink", width=style.CURVE, dash="dashed")
    for x in WELL_XI:
        g.point(x, eta(x), r=2.2)
    c.label(g(1.12, 2.4), "\\xi\\tan\\xi", pos="left", color="accent")
    c.label(g(2.6, 3.6), "-\\xi\\cot\\xi", pos="right")
    c.label(g(0.25, eta(0.25)), "\\eta = \\sqrt{z_0^2 - \\xi^2}", pos="above right")
