"""Q2, Chapter 3, fig:tnl-ex-width. T of electrons at barriers of one height and six widths (exr:tnl-width), computed
for an electron of 1.0 eV and a height of 3.5 eV, on a logarithmic scale.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import Walls  # noqa: E402

WIDTHS = (0.3, 0.4, 0.5, 0.6, 0.7, 0.8)
T = [Walls(1.0, [(3.5, a)]).t for a in WIDTHS]
assert [f"{t:.2g}" for t in (T[0], T[-1])] == ["0.025", "7.7e-06"], T
ALT = ("T on a logarithmic scale from ten to the minus 6 to 0.1 against the width from 0.2 to 0.9 nanometres. Six "
       "dots lie on a straight line, from 0.025 at 0.3 nanometres to 8 times ten to the minus 6 at 0.8.")


@figure("q2-03-ex-width", size=(WIDE, 2.5), alt=ALT)
def ex_width(c):
    g = ph.Frame(c, (0.2, 0.9), (-6, -1), box=(0, 0, 7.8, 4.1))
    g.axes("a", "T", "nm", "", xticks=[0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], yticks=[-6, -5, -4, -3, -2, -1],
           yticklabels=["10^{-6}", "10^{-5}", "10^{-4}", "0.001", "0.01", "0.1"], over=(0.12, 0.15))
    for a, t in zip(WIDTHS, T):
        c.point(g(a, math.log10(t)), color="accent", r=2.6)
