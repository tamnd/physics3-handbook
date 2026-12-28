"""Q2, Chapter 7, fig:agm-light. The density of two sums of harmonics, now and half a period later.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import lobes, theta  # noqa: E402

TOP = (theta(0, 0, 0) + theta(2, 0, 0)) ** 2 / 2
ALT = ("Four shapes around a centre with the axis z. a: a large lobe that points up, with a tiny one below. b: the same upside down. c: "
       "two equal lobes up and down with a narrow waist. d: a broad shape that is longer to the sides than along the axis, and "
       "equal above and below.")


@figure("q2-07-light", size=(FULL, 2.2), panels=4, share=False, alt=ALT)
def light(*panels):
    for p, (l, s, name) in zip(panels, ((1, 1, "now"), (1, -1, "half a period later"), (2, 1, "now"), (2, -1, "half a period later"))):
        p.view(-1.35, 1.35, -2.2, 2.3)
        k = 1.95 / TOP
        p.arrow((0, -2.15), (0, 2.2), color="ink", width=style.AXIS)
        p.label((0, 2.2), "z", pos="right", size="footnotesize", gap=4)
        line = lobes(lambda t: k * (theta(0, 0, t) + s * theta(l, 0, t)) ** 2 / 2)
        p.path(line, color="accent", width=style.CURVE, closed=True, fill="accent!25", layer=1)
        p.caption = name
