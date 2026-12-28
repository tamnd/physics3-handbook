"""Q2, Chapter 4, fig:qho-well. The potential energy of the two atoms of carbon monoxide as a Morse curve with the
stiffness 1902 N/m and the depth 11.2 eV, and the parabola with the same stiffness.
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import K, QE  # noqa: E402

DEPTH, RE = 11.2, 112.8                                              # eV, pm
A = math.sqrt(K / (2 * DEPTH * QE)) * 1e-12                          # 1/pm


def morse(x):
    return DEPTH * (1 - math.exp(-A * x)) ** 2


def spring(x):
    return 0.5 * K * (x * 1e-12) ** 2 / QE


def points(g, f, a, b, top, shift=0.0):
    return [g(x + shift, f(x)) for x in (a + (b - a) * i / 600 for i in range(601)) if f(x) <= top]


assert (f"{A * 1000:.1f}", f"{0.1 / A:.1f}", f"{spring(0.1 / A):.2f}") == ("23.0", "4.3", "0.11")
assert (f"{morse(-10):.2f}", f"{morse(10):.2f}", f"{spring(10):.2f}") == ("0.75", "0.47", "0.59")
ALT = ("Two graphs of the potential energy, each with a dashed parabola. Panel a, distance r from 80 to 260 "
       "picometres and energy to 14 electronvolts: the curve falls from the left as a steep wall to zero at 113, "
       "then rises more and more gently towards 11.2. The parabola leaves it on both sides. Panel b, the bottom "
       "enlarged, x from minus 12 to 12 picometres and energy to 0.8 electronvolts: the two curves lie almost on "
       "each other below 0.1. At 10 the curve is at 0.47, at minus 10 it is at 0.75, and the parabola is at 0.59.")


@figure("q2-04-well", size=(FULL, 2.7), panels=2, alt=ALT)
def well(a, b):
    g = ph.Frame(a, (80, 260), (0, 14), box=(0, 0, 4.4, 4.0))
    g.axes("r", "U", "pm", "eV", xticks=[100, 150, 200, 250], yticks=[0, 5, 10], over=(0.12, 0.1))
    a.curve(points(g, spring, -33, 147, 14, RE), color="ink", dash="dashed")
    a.curve(points(g, morse, -33, 147, 14, RE), color="accent")
    h = ph.Frame(b, (-12, 12), (0, 0.8), box=(0, 0, 4.4, 4.0))
    h.axes("x", "U", "pm", "eV", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.2, 0.4, 0.6, 0.8], over=(0.12, 0.1))
    b.curve(points(h, spring, -12, 12, 0.8), color="ink", dash="dashed")
    b.curve(points(h, morse, -12, 12, 0.8), color="accent")
    a.caption, b.caption = "the whole well", "the bottom"
