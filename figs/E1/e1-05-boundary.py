"""E1, Chapter 5, fig:cap-boundary. A small part of the surface of a positively charged conductor, the curve
y = -0.06 x^2, with the metal below it. Plus signs sit along the surface. Inside, E = 0. At one point the field close
outside is drawn along the outward normal n, with the size sigma/eps0. At another point a field along the surface is
drawn dashed and crossed out."""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A gently curved surface of a metal, with the metal tinted below it and plus signs along the surface. Inside "
       "the metal a label says E equals zero. At a point on the right, an arrow E points straight out of the "
       "surface, along the unit normal n, with the size sigma over epsilon zero. At a point on the left, a dashed "
       "arrow along the surface is crossed out.")


def y(x):
    return -0.06 * x * x


def normal(x):
    n = np.array([0.12 * x, 1.0])
    return n / math.hypot(*n)


@figure("e1-05-boundary", size=(WIDE, 1.9), alt=ALT)
def boundary(c):
    c.view(-3.2, 3.2, -1.4, 1.9)
    xs = np.linspace(-3.0, 3.0, 80)
    c.region([(x, y(x)) for x in xs] + [(3.0, -1.3), (-3.0, -1.3)], color="muted", k=0.85)
    c.path([(x, y(x)) for x in xs], color="ink", width=1.4)
    for x in np.linspace(-2.7, 2.7, 13):
        p = np.array([x, y(x)]) - 0.16 * normal(x)
        c.label(p, "+", pos="center", gap=0, color="accent", size="footnotesize", tick=True)
    c.text((-1.6, -0.85), "metal")
    c.label((0.2, -0.85), r"\mathbf{E} = 0", pos="center")
    x = 1.3
    p = np.array([x, y(x)])
    n = normal(x)
    c.arrow(p, p + 1.45 * n, color="accent", width=1.2, label=r"\mathbf{E}", pos="right")
    c.arrow(p, p + 0.5 * n, color="ink", width=0.8)
    c.label(p + 0.45 * n, r"\hat{\mathbf{n}}", pos="left")
    c.label(p + 1.2 * n, r"E = \sigma/\varepsilon_0", pos="right", gap=10)
    u = np.array([n[1], -n[0]])
    c.right_angle(p, p + u, p + n)
    x = -1.4
    p = np.array([x, y(x)]) + 0.08 * normal(x)
    t = np.array([1.0, -0.12 * x]) / math.hypot(1.0, 0.12 * x)
    c.arrow(p - 0.6 * t, p + 0.6 * t, color="muted", width=1.0, dash="dashed")
    m = p + 0.05 * normal(x)
    for d in ((0.18, 0.18), (0.18, -0.18)):
        c.segment(m - d, m + d, color="ink", width=1.0)
    c.label(p - 0.6 * t + 0.1 * normal(x), r"\mathbf{E}_\parallel", pos="above left")
