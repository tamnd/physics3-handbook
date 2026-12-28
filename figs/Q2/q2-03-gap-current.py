"""Q2, Chapter 3, fig:tnl-gap-current. The current of eq:tnl-gap-current against the distance by which the gap has
opened, as a part of its first value, for work functions of 0.6, 3.2 and 4.5 eV.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import ONE  # noqa: E402

RATE = {p: 2 * ONE * math.sqrt(p) / math.log(10) for p in (0.6, 3.2, 4.5)}            # powers of ten for each nm
assert [f"{r / 10:.2f}" for r in RATE.values()] == ["0.34", "0.80", "0.94"]
ALT = ("A graph with the opening of the gap from 0 to 0.5 nanometres and the current on a logarithmic scale from 1 "
       "down to ten to the minus 6. Three straight lines start at 1. The line for 0.6 electronvolts falls to 0.02 at "
       "0.5. The lines for 3.2 and 4.5 fall to ten to the minus 4 and to two times ten to the minus 5.")


@figure("q2-03-gap-current", size=(WIDE, 2.5), alt=ALT)
def gap_current(c):
    g = ph.Frame(c, (0, 0.5), (-6, 0), box=(0, 0, 6.8, 4.0))
    g.axes(r"\Delta s", "I", "nm", "", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[-6, -5, -4, -3, -2, -1, 0],
           yticklabels=["10^{-6}", "10^{-5}", "0.0001", "0.001", "0.01", "0.1", "1"], over=(0.12, 0.15))
    for p, r in RATE.items():
        g.curve(([0, 0.5], [0, -r / 2]), color="accent")
        c.label(g(0.5, -r / 2), rf"{p}\,\mathrm{{eV}}", pos="right", gap=6)
