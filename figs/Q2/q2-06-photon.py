"""Q2, Chapter 6, fig:cmt-photon. The product of the spreads of two crystals and its limit, against the phase.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import limit, near, product  # noqa: E402

for p in range(0, 91, 15):
    t = math.radians(p)
    assert near(product(p), math.sqrt(0.75 * (1 - 0.75 * math.cos(t) ** 2)), 9) and near(limit(p), math.sqrt(0.75) * math.sin(t), 9)
ALT = ("A graph against the phase from 0 to 90 degrees. The solid curve starts at 0.43 and rises to 0.87. The dashed curve "
       "starts at 0, stays below the solid one, comes close to it, and meets it at 90 degrees.")


@figure("q2-06-photon", size=(WIDE, 2.3), alt=ALT)
def photon(c):
    g = ph.Frame(c, (0, 90), (0, 1), box=(0, 0, 6.6, 3.4))
    g.axes(r"\varphi", "", "^\\circ", "", xticks=[0, 30, 60, 90], yticks=[0, 0.25, 0.5, 0.75, 1], over=(0.12, 0.1))
    g.curve(product, color="ink", width=style.CURVE)
    g.curve(limit, color="accent", width=style.CURVE, dash="dashed")
