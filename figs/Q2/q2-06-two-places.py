"""Q2, Chapter 6, fig:cmt-two-places. Three packets of C70 that reach the limit for the place at the slit and the place at the detector.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import HBAR, MASS, near  # noqa: E402

T, M = 1.33 / 200, MASS
LIMIT = HBAR * T / 2 / M * 1e12      # um^2


def spread(a, u):
    """The spread at the part u of the path, for the spread a at the slit and LIMIT/a at the detector."""
    b = LIMIT / a
    return math.sqrt(a * a * (1 - 2 * u) + (a * a + b * b) * u * u)


STARTS = [math.sqrt(LIMIT), 0.25, LIMIT / 0.25]
assert near(LIMIT, 0.251, 3) and near(STARTS[0], 0.501, 3) and near(LIMIT / 0.25, 1.006, 3)
assert all(near(spread(a, 1) * a, LIMIT, 9) for a in STARTS)
ALT = ("Three bands that run from a slit on the left to a detector on the right. a: the band is 1 micrometre wide at both "
       "ends and a little thinner in the middle. b: it is half a micrometre wide at the slit and opens to 2 at the detector. "
       "c: it is 2 micrometres wide at the slit and closes to half a micrometre at the detector.")


@figure("q2-06-two-places", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def places(*canvases):
    us = [i / 60 for i in range(61)]
    for i, (c, a) in enumerate(zip(canvases, STARTS)):
        g = ph.Frame(c, (0, 1.33), (-1.3, 1.3), box=(0, 0, 3.4, 3.0))
        c.region([g(1.33 * u, spread(a, u)) for u in us] + [g(1.33 * u, -spread(a, u)) for u in us[::-1]], color="accent",
                 k=0.6, edge="accent")
        c.segment(g(0, 0), g(1.33, 0), color="muted", width=style.CTRL, dash="dashed")
        c.segment(g(1.33, -1.3), g(1.33, 1.3), color="ink", width=style.CURVE)
        for e in (-1, 1):
            c.segment(g(0, e * 1.3), g(0, e * a), color="ink", width=style.CURVE)
        for y in (-1, 0, 1):
            c.tick(g(0, y), (1, 0))
            if i == 0:
                c.label(g(0, y), str(y), pos="left", size="footnotesize", gap=5, tick=True)
        if i == 0:
            c.label(g(0, 1.3), r"x\ (\mathrm{\mu m})", pos="above", size="footnotesize", gap=4)
        c.text(g(0.03, -1.3), "slit", pos="below", size="footnotesize", gap=4)
        c.text(g(1.3, -1.3), "detector", pos="below", size="footnotesize", gap=4)
        c.view(-0.6, 3.9, -0.6, 3.6)
    for c, t in zip(canvases, ("equal at both ends", "thin at the slit", "thin at the detector")):
        c.caption = t
