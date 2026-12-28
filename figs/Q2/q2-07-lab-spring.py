"""Q2, Chapter 7, fig:agm-lab-spring. The extension of the bond of carbon monoxide against l.
"""

import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import near  # noqa: E402

HBAR, INERTIA, SPRING, R0 = 1.054571817e-34, 1.4560e-46, 1876.0, 113.09e-12


def longer(l):
    return l * (l + 1) * HBAR ** 2 / (INERTIA * SPRING * R0) * 1e12


assert near(longer(1), 0.0007, 4) and near(longer(14), 0.076, 3)
ALT = ("The extension of the bond in picometres from 0 to 0.08 against l from 0 to 14. Fifteen dots rise faster and faster, from 0 at 0 and "
       "0.0007 at 1 to 0.022 at 7 and 0.076 at 14.")


@figure("q2-07-lab-spring", size=(WIDE, 2.4), alt=ALT)
def spring(c):
    g = ph.Frame(c, (0, 15), (0, 0.08), box=(0, 0, 7.2, 3.4))
    g.axes("l", "s", "", "pm", xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=[0, 0.02, 0.04, 0.06, 0.08], over=(0.25, 0.35))
    for l in range(15):
        c.point(g(l, longer(l)), color="accent", r=2.4)
