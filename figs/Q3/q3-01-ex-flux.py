"""Q3, Chapter 1, fig:sym-ex-flux. The levels of a ring of three atoms with a phase for each step.
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG, WAVES, act  # noqa: E402


def level(k, d):
    return -2 * math.cos((d - 120 * k) * DEG)


for d in (0, 25, 60, 143):
    w = cmath.exp(1j * d * DEG)
    law = ((0, -1 / w, -w), (-w, 0, -1 / w), (-1 / w, -w, 0))
    for k in WAVES:
        assert all(abs(u - level(k, d) * v) < 1e-9 for u, v in zip(act(law, WAVES[k]), WAVES[k], strict=True))
ALT = ("Three curves of energy against the phase from 0 to 180 degrees. At 0 one curve starts at minus 2A and two start together at plus A. The lowest one rises, "
       "one of the pair falls and one rises. At 60 degrees two curves cross at minus A and the third is at plus 2A. At 120 degrees one is at minus 2A and two cross at plus A. At 180 degrees two "
       "meet at minus A and one is at plus 2A.")


@figure("q3-01-ex-flux", size=(0.85 * FULL, 2.6), alt=ALT)
def flux(c):
    f = ph.Frame(c, (0, 180), (-2.5, 2.5), box=(0, 0, 6.6, 3.8))
    f.axes(r"\varphi", "E/A", "°", "", xticks=range(0, 181, 30), yticks=range(-2, 3))
    for k, color in ((0, "accent"), (1, "ink"), (-1, "series2")):
        f.curve(lambda d, k=k: level(k, d), n=180, color=color)
