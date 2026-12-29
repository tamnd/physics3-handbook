"""Q2, Chapter 11, fig:ptb-ex-fan. The level n = 4 of hydrogen in an electric field.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

STEP = 6 * 5.29177e-11 * 1e7 * 1000  # meV at 10^7 V/m
assert near(STEP, 3.175, 1e-3)
ALT = ("Seven straight lines that start together at zero and spread out evenly against the electric field, from 0 to ten million volts per metre. At the right end they "
       "are at 0, plus and minus 3.2, plus and minus 6.4, and plus and minus 9.5 milli-electronvolts.")


@figure("q2-11-ex-fan", size=(0.85 * FULL, 2.8), alt=ALT)
def fan(c):
    g = ph.Frame(c, (0, 1), (-10, 10), box=(0, 0, 6.6, 4.4))
    g.axes(r"\mathcal{E}\ (10^7\ \mathrm{V/m})", r"\Delta E", "", "meV", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"],
           yticks=range(-10, 11, 2), yticklabels=[str(y) if y % 4 == 2 or y == 0 else "" for y in range(-10, 11, 2)], over=(0.2, 0.25))
    for k in range(-3, 4):
        c.segment(g(0, 0), g(1, k * STEP), color="accent", width=style.CURVE)
