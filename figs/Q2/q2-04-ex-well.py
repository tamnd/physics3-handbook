"""Q2, Chapter 4, fig:qho-ex-well. The potential energy of hydrogen chloride near its bond length as a Morse curve
with the stiffness 516 N/m and the depth 4.62 eV (huber1979), on squared paper.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import QE  # noqa: E402

STIFF, DEPTH = 516.0, 4.62
A = math.sqrt(STIFF / (2 * DEPTH * QE)) * 1e-12


def well(x):
    return DEPTH * (1 - math.exp(-A * x)) ** 2


assert (f"{well(-10):.3f}", f"{well(10):.3f}") == ("0.195", "0.134")
ALT = ("The potential energy from 0 to 0.24 electronvolts against x from minus 12 to 12 picometres, on squared "
       "paper. The curve is a valley with its bottom at 0, a little steeper on the left. It passes through 0.195 at "
       "minus 10 and through 0.134 at 10.")


@figure("q2-04-ex-well", size=(WIDE, 2.6), alt=ALT)
def ex_well(c):
    g = ph.Frame(c, (-12, 12), (0, 0.24), box=(0, 0, 8.0, 4.0))
    for i in range(-12, 13):
        c.segment(g(i, 0), g(i, 0.24), color="muted", width=style.CTRL if i % 5 == 0 else 0.2)
    for i in range(25):
        c.segment(g(-12, i / 100), g(12, i / 100), color="muted", width=style.CTRL if i % 4 == 0 else 0.2)
    g.axes("x", "U", "pm", "eV", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.04, 0.08, 0.12, 0.16, 0.2, 0.24],
           over=(0.15, 0.1))
    xs = [-12 + 24 * i / 400 for i in range(401)]
    c.curve([g(x, well(x)) for x in xs if well(x) <= 0.24], color="accent")
