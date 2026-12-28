"""Q2, Chapter 3, fig:tnl-ex-hill. The hill U = 3.2 eV (x/s) exp(1 - x/s) with s = 0.35 nm, on graph paper, for
exr:tnl-skew.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import gamow  # noqa: E402

def hill(x):
    return 3.2 * x / 0.35 * math.exp(1 - x / 0.35)


assert [f"{hill(x):.2f}" for x in (0.1, 0.3, 0.5, 0.7, 0.9, 1.1)] == ["1.87", "3.16", "2.98", "2.35", "1.71", "1.18"]
assert f"{gamow(hill, 1.0, 0, 2):.1f} {gamow(hill, 1.5, 0, 2):.1f}" == "12.3 8.9"
ALT = ("The potential energy from 0 to 3.5 electronvolts against x from 0 to 1.4 nanometres, on graph paper. The "
       "curve starts at zero, climbs steeply to a top of 3.2 at 0.35 and falls slowly, through 2.4 at 0.7, 1.4 at "
       "1.0 and 0.7 at 1.4.")


@figure("q2-03-ex-hill", size=(WIDE, 2.9), alt=ALT)
def ex_hill(c):
    g = ph.Frame(c, (0, 1.4), (0, 3.5), box=(0, 0, 8.0, 5.0))
    for i in range(1, 15):
        c.segment(g(i / 10, 0), g(i / 10, 3.5), color="muted!50", width=style.AXIS)
        c.segment(g(0, i / 4), g(1.4, i / 4), color="muted!50", width=style.AXIS)
    g.axes("x", "U", "nm", "eV", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4], yticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5],
           over=(0.12, 0.12))
    g.curve(hill, n=300, color="accent")
