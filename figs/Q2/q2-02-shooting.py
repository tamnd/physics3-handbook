"""Q2, Chapter 2, fig:sst-shooting. Three shots into the well of 0.5 nm and 10 eV at 0.92, 0.961 and 1.00 eV: from the
left with a pure tail, then exactly through each piece (eq:sst-curvature with constant potentials).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import EPS, Z10, radius  # noqa: E402

LEVEL = 10 * (Z10[0] / radius(10, 0.5)) ** 2
ALT = ("Three panels with a grey well in the middle. In each a curve starts as a small tail on the left and makes one "
       "bump in the well. In panel a it comes out on the right above the axis and runs up out of the picture. In "
       "panel b it falls to the axis and stays there. In panel c it crosses the axis and runs down out of the picture.")
WORDS = [r"0.92\,\mathrm{eV}", r"0.961\,\mathrm{eV}", r"1.00\,\mathrm{eV}"]


def shot(e):
    k, q = math.sqrt(e / EPS), math.sqrt((10 - e) / EPS)
    p, s = math.cos(-0.25 * k), math.sin(-0.25 * k)
    y0, d0 = 0.3, 0.3 * q
    a, b = y0 * p - d0 / k * s, y0 * s + d0 / k * p                 # inside a cos kx + b sin kx
    y1, d1 = a * math.cos(0.25 * k) + b * math.sin(0.25 * k), k * (b * math.cos(0.25 * k) - a * math.sin(0.25 * k))
    up, down = (y1 + d1 / q) / 2, (y1 - d1 / q) / 2

    def f(x):
        if x < -0.25:
            return y0 * math.exp(q * (x + 0.25))
        if x <= 0.25:
            return a * math.cos(k * x) + b * math.sin(k * x)
        return up * math.exp(q * (x - 0.25)) + down * math.exp(-q * (x - 0.25))
    return f, up


UPS = [shot(e)[1] for e in (0.92, LEVEL, 1.00)]
assert UPS[0] > 0.001 and abs(UPS[1]) < 1e-9 and UPS[2] < -0.001


@figure("q2-02-shooting", size=(FULL, 2.0), panels=3, share=True, alt=ALT)
def shooting(*panels):
    for c, e, name in zip(panels, (0.92, LEVEL, 1.00), WORDS):
        g = ph.Frame(c, (-0.6, 0.65), (-0.9, 1.6), box=(0, 0, 4.3, 3.0))
        c.region([g(-0.25, -0.9), g(0.25, -0.9), g(0.25, 1.6), g(-0.25, 1.6)], color="muted", k=0.8)
        c.arrow(g(-0.6, 0), g(0.72, 0), color="ink", width=style.AXIS)
        c.label(g(0.72, 0), "x", pos="right", gap=2)
        f, _ = shot(e)
        pts = [g(-0.6 + 1.25 * i / 500, f(-0.6 + 1.25 * i / 500)) for i in range(501)
               if -0.9 <= f(-0.6 + 1.25 * i / 500) <= 1.6]
        c.curve(pts, color="accent")
        c.caption = f"${name}$"
