"""Q2, Chapter 13, fig:tdp-lab-share. The share of the energy that goes over, by the formula and by the modes of the string.
"""

import math
import os
import sys

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13b import G, near, share  # noqa: E402

OM, ELL = 0.109, 0.526


def rule(cm):
    d = math.sqrt(G / ELL) - math.sqrt(G / (ELL + cm / 100))
    return OM ** 2 / (OM ** 2 + d * d)


assert all(near(rule(k), s, 2) for k, s in ((1, 0.88), (2, 0.65), (3, 0.46), (4, 0.33), (5, 0.24)))
ALT = ("The share against the extra length of the thread from 0 to 6 centimetres. A line falls from 1 at zero over 0.88, 0.65, 0.46 and 0.33 to 0.24 at 5. "
       "Six red points at 0 to 5 centimetres lie on the line or a little below it.")


@figure("q2-13-lab-share", size=(4.4, 2.6), alt=ALT)
def shares(c):
    f = ph.Frame(c, (0, 6), (0, 1.1), box=(0, 0, 7.6, 4.2))
    f.axes(r"\Delta L", "S", "cm", "", xticks=range(7), yticks=(0, 0.25, 0.5, 0.75, 1), over=(0.3, 0.25))
    f.curve(rule, color="ink", n=120)
    for k in range(6):
        f.point(k, share(k / 100), color="accent", r=2.8)
