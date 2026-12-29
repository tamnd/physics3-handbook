"""Q2, Chapter 13, fig:tdp-sinc. The function of the first order for a push and for one that lasts twice as long.
"""

import math
import os
import sys

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near  # noqa: E402


def g(x, t):
    """The function sin^2(x t/2) / x^2 for the detuning x."""
    return t * t / 4 if abs(x) < 1e-9 else (math.sin(x * t / 2) / x) ** 2


AREA = [sum(g(0.01 * k, t) for k in range(-200000, 200001)) * 0.01 for t in (1, 2)]
assert near(AREA[0], math.pi / 2, 2) and near(AREA[1], math.pi, 2)
ALT = ("Two curves over the detuning times the length of the first push, divided by 2 pi, from minus 3 to 3. The black one has the height one quarter in the middle and its first zeros at plus and minus 1. "
       "The red one has the height 1, its first zeros at plus and minus one half, and low side peaks. The areas under the main peaks are tinted.")


@figure("q2-13-sinc", size=(4.8, 2.8), alt=ALT)
def sinc(c):
    f = ph.Frame(c, (-3, 3), (0, 1.1), box=(0, 0, 8.6, 4.4))
    f.axes(r"\delta t_1/2\pi", r"\sin^2(\delta t/2)/\delta^2", "", "", xticks=range(-3, 4), yticks=(0.25, 0.5, 1),
           yticklabels=(r"\tfrac14t_1^2", r"\tfrac12t_1^2", "t_1^2"), over=(0.3, 0.25))
    for t, col, k in ((2, "accent", 0.88), (1, "ink", 0.8)):
        xs = [-1 / t + 2 / t * i / 80 for i in range(81)]
        c.region([f(x, g(2 * math.pi * x, t)) for x in xs], color=col, k=k)
        f.curve(lambda x, t=t: g(2 * math.pi * x, t), color=col, n=300)
    c.label(f(0.3, 0.6), "t = 2t_1", pos="right", color="accent", gap=5)
    c.label(f(0.62, 0.12), "t = t_1", pos="right", gap=5)
