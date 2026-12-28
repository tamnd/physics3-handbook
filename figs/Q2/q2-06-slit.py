"""Q2, Chapter 6, fig:cmt-slit. The spot behind a slit in a parallel beam of C70, for three widths of the slit (Fresnel).
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import H, L2, MASS, near  # noqa: E402

LL = H / (MASS * 200) * L2 * 1e12    # wavelength times distance, um^2
XS = [i / 20 for i in range(-200, 201)]
SLITS = [10, 3, 0.5]


def spot(a, x, n=400):
    d = a / n
    return abs(sum(cmath.exp(1j * math.pi * (x + a / 2 - (i + 0.5) * d) ** 2 / LL) for i in range(n)) * d) ** 2 / LL


def width(a):
    """Full width at half height."""
    v = [spot(a, i / 100) for i in range(700)]
    return 2 * max(i for i, y in enumerate(v) if y >= max(v) / 2) / 100


assert near(0.886 * LL, 2.8, 1) and near(math.sqrt(0.886 * LL), 1.7, 1)
assert near(width(3), 1.1, 1) and abs(width(0.5) - 0.886 * LL / 0.5) < 0.1 and 8 < width(10) < 9
ALT = ("Three curves of the number of molecules on a screen, 20 micrometres across, each with a grey bar for the shadow of the "
       "slit. a: a slit of 10 micrometres. The spot fills the shadow and has ripples. b: a slit of 3 micrometres. The spot is "
       "one tall peak, thinner than the shadow. c: a slit of 0.5 micrometres. The spot is a low hill about 6 micrometres "
       "wide, much wider than the shadow.")


@figure("q2-06-slit", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def slit(*canvases):
    for c, a in zip(canvases, SLITS):
        g = ph.Frame(c, (-10, 10), (0, 1.1), box=(0, 0, 3.8, 2.8))
        c.region([g(-a / 2, 0), g(a / 2, 0), g(a / 2, 1.1), g(-a / 2, 1.1)], color="muted", k=0.2, edge=None)
        v = [spot(a, x) for x in XS]
        c.path([g(x, y / max(v)) for x, y in zip(XS, v)], color="accent", width=style.CURVE)
        c.segment(g(-10, 0), g(10, 0), color="ink", width=style.AXIS)
        for x in (-10, -5, 0, 5, 10):
            c.tick(g(x, 0), (0, 1))
            c.label(g(x, 0), str(x), pos="below", size="footnotesize", gap=3, tick=True)
        c.label(g(0, 0), r"x\ (\mathrm{\mu m})", pos="below", size="footnotesize", gap=16)
        c.view(-0.3, 4.1, -1.0, 3.0)
    for c, t in zip(canvases, (r"a slit of 10 micrometres", "3 micrometres", "0.5 micrometres")):
        c.caption = t
