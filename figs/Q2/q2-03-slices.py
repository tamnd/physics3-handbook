"""Q2, Chapter 3, fig:tnl-slices. A smooth hill with one steep side for an electron of 1.0 eV, cut into slices of 0.1
nm between the turning points, and the constant kappa of the tail in each place. The exponent G is twice the area.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import ONE, gamow  # noqa: E402

E, TOP, S = 1.0, 2.4, 0.4


def hill(x):
    s = max(0.0, (x - 0.2) / S)
    return TOP * s ** 2 * math.exp(2 * (1 - s))


def cross(lo, hi):
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (hill(m) - E) * (hill(lo) - E) > 0 else (lo, m)
    return lo


X1, X2 = cross(0.21, 0.2 + S), cross(0.2 + S, 2.2)
assert f"{X1:.2f} {X2:.2f} {gamow(hill, E, X1, X2):.1f}" == "0.33 1.10 6.8"
ALT = ("Two graphs with the same x axis from 0 to 1.6 nanometres. Panel a: the potential energy climbs steeply to a "
       "rounded top of 2.4 electronvolts at 0.6 and falls more slowly. A dashed line at 1 electronvolt cuts it at x "
       "1 and x 2. Between these points the grey part of the hill is cut into thin upright slices. Panel b: kappa is "
       "zero at x 1, rises to 6 per nanometre above the top of the hill and falls back to zero at x 2. The area "
       "under the curve is grey.")


@figure("q2-03-slices", size=(FULL, 2.6), panels=2, alt=ALT)
def slices(a, b):
    g = ph.Frame(a, (0, 1.6), (0, 3), box=(0, 0, 4.4, 4.0))
    xs = [X1 + (X2 - X1) * i / 100 for i in range(101)]
    a.region([g(x, hill(x)) for x in xs], color="muted", k=0.7)
    for i in range(1, 8):
        x = X1 + (X2 - X1) * i / 8
        a.segment(g(x, E), g(x, hill(x)), color="ink", width=style.AXIS)
    g.axes("x", "U", "nm", "eV", xticks=[0, 0.5, 1, 1.5], yticks=[0, 1, 2, 3], over=(0.12, 0.1))
    g.curve(hill, n=300, color="accent")
    a.segment(g(0, E), g(1.6, E), color="ink", width=style.CTRL, dash="dashed")
    a.label(g(1.6, E), "E", pos="above", gap=4)
    for x, n in ((X1, "x_1"), (X2, "x_2")):
        a.point(g(x, E), color="accent", r=2.4)
        a.segment(g(x, 0), g(x, E), color="ink", width=style.AXIS, dash="dotted")
        a.label(g(x, 0), n, pos="above right" if x < 0.6 else "above left", gap=5)
    h = ph.Frame(b, (0, 1.6), (0, 8), box=(0, 0, 4.4, 4.0))
    ks = [ONE * math.sqrt(max(0.0, hill(x) - E)) for x in xs]
    b.region([h(x, k) for x, k in zip(xs, ks)], color="muted", k=0.7)
    h.axes("x", r"\kappa", "nm", r"nm^{-1}", xticks=[0, 0.5, 1, 1.5], yticks=[0, 2, 4, 6, 8], over=(0.12, 0.1))
    fine = [X1 + (X2 - X1) * (1 - math.cos(math.pi * i / 200)) / 2 for i in range(201)]
    h.curve((fine, [ONE * math.sqrt(max(0.0, hill(x) - E)) for x in fine]), color="accent")
    b.label(h((X1 + X2) / 2, 2.2), "G/2", pos="center")
    for x, n in ((X1, "x_1"), (X2, "x_2")):
        b.label(h(x, 0), n, pos="above left" if x < 0.6 else "above right", gap=5)
    a.caption, b.caption = "the hill", "the constant of the tail"
