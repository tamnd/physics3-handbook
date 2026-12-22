"""F4, Chapter 1, fig:anf-strip. The field of a charged strip, and its size beyond an edge.

Phi = -(lambda/2 pi eps0) arccosh(z/c) of eq:anf-strip. With z = c cosh(xi + i eta) the equipotentials are xi = const
and the field lines eta = const. (a) In units with c = 1: the strip from -c to c (thick), the ellipses
x = cosh(xi) cos(t), y = sinh(xi) sin(t) for xi = 0.35, 0.7 and 1.05 (dashed; foci at the edges), and the hyperbolas
x = cosh(s) cos(eta), y = sinh(s) sin(eta) for eta = k pi/8 (ink, arrows away from the strip). (b) For c = 1.0 cm and
lambda = 1.0 nC/m, K = lambda/(2 pi eps0) = 17.9751 V (eps0 of constants.yaml): the size of the field at the
distance d beyond the edge along the line of the strip, K/sqrt(d(2c + d)) (accent), the edge law K/sqrt(2cd)
(dashed) and the line charge K/(c + d) (dotted), on logarithmic axes for 0.01 cm <= d <= 10 cm. At d = 1 mm the
field is 3922.49 V/m (asserted, ex:anf-strip-edge).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EPS0 = 8.8541878188e-12
C, LAM = 0.010, 1.0e-9
K = LAM / (2 * math.pi * EPS0)
assert round(K, 4) == 17.9751


def exact(d):
    return K / math.sqrt(d * (2 * C + d))


def edge(d):
    return K / math.sqrt(2 * C * d)


def line(d):
    return K / (C + d)


assert round(exact(0.001), 2) == 3922.49 and round(edge(0.001), 2) == 4019.36 and round(line(0.001), 2) == 1634.10
z = 1.0 + 1e-3 + 0j            # check the closed form against the derivative of arccosh, in units of c
assert abs(abs(1 / np.sqrt(z * z - 1)) - 1 / math.sqrt(1e-3 * 2.001)) < 1e-9

ALT = ("(a) A thick horizontal segment, the strip, seen end on. Dashed ellipses round it have their foci at its two "
       "ends. Lines with arrows leave the strip in all directions: from the middle they go straight up and down, "
       "from points nearer the ends they bend outward, and beyond each end a line runs straight along the axis; "
       "they crowd near the ends. (b) A graph on logarithmic axes of the size of the field against the distance "
       "beyond the edge, from 0.01 to 10 cm: the coloured curve follows a dashed straight line of slope minus one "
       "half at small distances, and bends to follow a dotted curve, the field of a line charge, at large ones.")


@figure("f4-01-strip", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def strip(a, b):
    a.view(-2.6, 2.6, -2.0, 2.0)
    t = np.linspace(0, 2 * math.pi, 241)
    for xi in (0.35, 0.7, 1.05):
        a.path(np.stack([math.cosh(xi) * np.cos(t), math.sinh(xi) * np.sin(t)], 1), color="muted",
               width=style.CTRL, dash="dashed")
    s = np.linspace(0.0, 2.2, 200)
    for k in range(16):
        eta = k * math.pi / 8
        pts = np.stack([np.cosh(s) * math.cos(eta), np.sinh(s) * math.sin(eta)], 1)
        a.path(pts, color="ink", width=style.VECTOR)
        i = int(np.argmin(np.abs(s - 0.85)))
        d = pts[i + 1] - pts[i]
        a.arrow(pts[i], pts[i] + 0.05 * d / np.hypot(*d), color="ink", width=style.VECTOR)
    a.segment((-1.0, 0.0), (1.0, 0.0), color="ink", width=2.4)
    a.caption = "field lines and equipotentials"

    f = ph.Frame(b, (-2, 1), (2, 4.5), box=(0, 0, 2.3, 1.75))
    f.axes("d", "|\\mathbf{E}|", "cm", "V/m", xticks=[-2, -1, 0, 1], yticks=[2, 3, 4],
           xticklabels=["0.01", "0.1", "1", "10"], yticklabels=["10^2", "10^3", "10^4"], grid=True)
    for fn, col, dash in ((edge, "ink", "dashed"), (line, "ink", "dotted"), (exact, "accent", "solid")):
        f.curve(lambda x, fn=fn: math.log10(fn(10 ** x / 100)), -2, 1, color=col, dash=dash,
                width=style.CURVE if col == "accent" else style.VECTOR)
    b.caption = "the field beyond the edge"
