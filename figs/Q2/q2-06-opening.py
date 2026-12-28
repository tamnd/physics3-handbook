"""Q2, Chapter 6, fig:cmt-opening. The width of the C70 beam against the width of the slit, both with equal factors.

Dots: data/Q2/nairz2002, figure 3. Curves: calculated for waves and for balls with the dimensions of the paper.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import BEAM, balls, waves  # noqa: E402

X0, KX, Y0, KY = math.log10(0.04), 3.0, math.log10(10), 6.2
CURVE = [(a, waves(a)) for a in (0.055, 0.07, 0.09, 0.12, 0.16, 0.22, 0.3, 0.4, 0.55, 0.75, 1.0, 1.4, 2.0, 2.7, 3.6, 4.6, 5.8, 7.2,
                                 9, 11, 13.5, 16.5, 20)]
SHADOW = [(a, balls(a)) for a in (0.055, 1.5, 2.7, 3.6, 4.6, 5.8, 7.2, 9, 11, 13.5, 16.5, 20)]
assert 1.0 <= min(CURVE, key=lambda q: q[1])[0] <= 2.0 and all(abs(waves(a) / w - 1) < 0.16 for a, w, _ in BEAM)
ALT = ("A plot with equal factors on both axes. Across: the width of the slit from 0.05 to 20 micrometres. Up: the width of "
       "the beam from 10 to 60 micrometres. Twelve dots with bars make a valley. From the right they fall from 40 to 17, "
       "stay near 17 between 4 and 1 micrometre, and rise on the left to 42 at 0.07 micrometres. A solid curve runs "
       "through the dots. A dotted curve stays level at 16 on the left.")


def at(a, w):
    return KX * (math.log10(a) - X0), KY * (math.log10(w) - Y0)


@figure("q2-06-opening", size=(FULL, 3.0), alt=ALT)
def opening(c):
    xe, ye = at(30, 64)
    for a in (0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20):
        c.segment(at(a, 10), (at(a, 10)[0], ye), color="light", width=style.GRID)
        c.tick(at(a, 10), (0, 1))
        c.label(at(a, 10), f"{a:g}", pos="below", size="footnotesize", gap=3, tick=True)
    for w in (10, 20, 30, 40, 60):
        c.segment((0, at(1, w)[1]), (xe, at(1, w)[1]), color="light", width=style.GRID)
        c.tick((0, at(1, w)[1]), (1, 0))
        c.label((0, at(1, w)[1]), f"{w}", pos="left", size="footnotesize", gap=3, tick=True)
    c.arrow((0, 0), (xe + 0.1, 0), color="ink", width=style.AXIS)
    c.arrow((0, 0), (0, ye + 0.1), color="ink", width=style.AXIS)
    c.text((xe / 2, -0.55), "width of the slit in micrometres", pos="below", size="footnotesize")
    c.text((0, ye + 0.1), "width of the beam in micrometres", pos="above right", size="footnotesize", gap=3)
    c.path([at(*q) for q in SHADOW], color="ink", width=style.VECTOR, dash="dotted")
    c.path([at(*q) for q in CURVE], color="ink", width=style.CURVE)
    for a, w, e in BEAM:
        c.segment(at(a, w - e), at(a, w + e), color="accent", width=style.CTRL)
        c.point(at(a, w), color="accent", r=2.6)
    c.text(at(0.105, 41), "waves", pos="right", size="footnotesize")
    c.text(at(0.12, 16), "balls", pos="below", size="footnotesize", gap=4)
    c.view(-0.6, xe + 0.3, -0.95, ye + 0.5)
