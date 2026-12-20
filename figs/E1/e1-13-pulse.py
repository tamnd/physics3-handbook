"""E1, Chapter 13, fig:emw-pulse. A pulse E_x = f(z - ct) at t = 0, 10 ns and 20 ns.

f is a lopsided bump, steep in front and long behind, so that the eye can check that the shape does not change:
f(s) = exp(-(s/0.35)^2) for s > 0 and exp(-(s/0.8)^2) for s < 0 (s in m). In 10 ns the pulse moves c * 10 ns =
3.00 m. The dot marks f = 0.5 on the back of the pulse, at s = -0.8 sqrt(ln 2) on each copy.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_13 import C

TIMES = (0.0, 10e-9, 20e-9)
COLORS = ("series1", "series2", "series3")
S_HALF = -0.8 * math.sqrt(math.log(2))


def f(s):
    s = np.asarray(s, float)
    return np.where(s > 0, np.exp(-(s / 0.35) ** 2), np.exp(-(s / 0.8) ** 2))


assert abs(float(f(S_HALF)) - 0.5) < 1e-12
assert abs(C * 10e-9 - 3.0) < 0.01

ALT = ("A graph of the field E x against z, from minus 2 to 9 metres. Three copies of the same lopsided bump, steep "
       "on its right side and long on its left, labelled t equals 0, t equals 10 nanoseconds and t equals 20 "
       "nanoseconds. Their peaks are at 0, 3 and 6 metres. A dot on the back of each bump, at half its height, "
       "marks the same point of the shape on each copy.")


@figure("e1-13-pulse", size=(FULL * 0.9, 1.9), aspect="auto", alt=ALT)
def pulse(c):
    fr = ph.Frame(c, (-2, 9), (0, 1.25), box=(0, 0, 9, 2.4))
    fr.axes("z", "E_x", "m", "", xticks=range(-2, 10), yticks=(), grid=False)
    for t, col in zip(TIMES, COLORS, strict=True):
        z0 = C * t
        fr.curve((np.linspace(-2, 9, 400), f(np.linspace(-2, 9, 400) - z0)), color=col)
        fr.point(z0 + S_HALF, 0.5, color=col, r=2.0)
        lab = "t = 0" if t == 0 else f"t = {round(t * 1e9)}~\\mathrm{{ns}}"
        c.label(fr(z0 + 0.15, 1.0), lab, pos="above right", color=col)
