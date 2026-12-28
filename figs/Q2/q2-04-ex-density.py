"""Q2, Chapter 4, fig:qho-ex-density. The density of the state n = 3 of a calcium ion (40.0 u) in a trap with the
frequency 1.0 MHz, on squared paper.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import HB, U, state  # noqa: E402

X0 = math.sqrt(HB / (40.0 * U * 2 * math.pi * 1.0e6)) * 1e9          # nm
assert (f"{X0:.1f}", f"{X0 * math.sqrt(1.5):.1f}") == ("15.9", "19.5")
ALT = ("The density from 0 to 0.032 per nanometre against x from minus 60 to 60 nanometres, on squared paper. It has "
       "four bumps and touches zero at about minus 19.5, at 0 and at 19.5. The two outer bumps, near minus 33 and "
       "33, are the highest and reach 0.027.")


@figure("q2-04-ex-density", size=(WIDE, 2.4), alt=ALT)
def ex_density(c):
    g = ph.Frame(c, (-60, 60), (0, 0.032), box=(0, 0, 8.0, 3.6))
    for i in range(-12, 13):
        c.segment(g(5 * i, 0), g(5 * i, 0.032), color="muted", width=style.CTRL if i % 4 == 0 else 0.2)
    for i in range(17):
        c.segment(g(-60, i / 500), g(60, i / 500), color="muted", width=0.2)
    g.axes("x", r"\lvert\psi\rvert^2", "nm", r"\mathrm{nm}^{-1}", xticks=[-60, -40, -20, 0, 20, 40, 60],
           yticks=[0, 0.01, 0.02, 0.03], over=(0.15, 0.1))
    g.curve(lambda x: state(3, x / X0) ** 2 / X0, n=400, color="accent")
