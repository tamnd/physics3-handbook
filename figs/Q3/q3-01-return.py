"""Q3, Chapter 1, fig:sym-return. The width of a free electron whose wave function gets a star after 50 fs, and the motion of the parts of its bell.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import near  # noqa: E402

HBAR, ME = 1.054571817e-34, 9.1093837139e-31
V = HBAR / (2 * 1e-9) / ME * 1e-6              # the spread of the velocities in nm/fs
STAR = 50


def width(t):
    return math.hypot(1, V * t)


assert near(V * 1e3, 57.9, 1) and near(V * STAR, 2.89, 2) and near(width(STAR), 3.06, 2)
ALT = ("Picture a: the width of the bell in nanometres, from 0 to 7, against the time from 0 to 120 femtoseconds. The red line rises from 1 to 3.1 at 50 fs, falls "
       "back to 1 at 100 fs and rises again. A dashed line goes on rising to 7. Picture b: a wide bell. A row of dark arrows above the axis points away from the middle, longer "
       "towards the outside. A row of red arrows below it points towards the middle.")


@figure("q3-01-return", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def back(a, b):
    f = ph.Frame(a, (0, 120), (0, 7), box=(0, 0, 4.4, 3.4))
    f.axes("t", r"\Delta x", "fs", "nm", xticks=[0, 25, 50, 75, 100], yticks=range(0, 8), grid=False)
    f.curve(width, STAR, 120, color="muted", dash="dashed")
    f.curve(width, 0, STAR, color="ink")
    f.curve(lambda t: width(2 * STAR - t), STAR, 120, color="accent")
    f.point(STAR, width(STAR), color="accent", r=2.4)
    a.text(f(STAR, width(STAR) - 0.5), "star", pos="below", size="footnotesize", gap=2)
    s = width(STAR)
    g = ph.Frame(b, (-9, 9), (0, 1), box=(0, 0.9, 4.6, 3.3))
    b.region([g(x / 10, math.exp(-(x / 10) ** 2 / (2 * s * s))) for x in range(-90, 91)] + [g(9, 0), g(-9, 0)], color="muted", k=0.7)
    b.path([g(x / 10, math.exp(-(x / 10) ** 2 / (2 * s * s))) for x in range(-90, 91)], color="ink", width=style.CURVE)
    b.arrow(g(-9.2, 0), g(9.8, 0), color="ink", width=style.AXIS)
    b.label(g(9.8, 0), "x", pos="right", gap=3)
    for x in (-6, -4, -2, 2, 4, 6):
        d = 0.42 * x
        b.arrow((g(x, 0)[0], 0.55), (g(x + d, 0)[0], 0.55), color="ink", width=style.VECTOR)
        b.arrow((g(x, 0)[0], 0.15), (g(x - d, 0)[0], 0.15), color="accent", width=style.VECTOR)
    b.view(-0.1, 5.0, -0.1, 3.5)
    a.caption, b.caption = "the width", "the motion at 50 fs"
