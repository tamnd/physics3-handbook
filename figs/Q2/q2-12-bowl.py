"""Q2, Chapter 12, fig:vwk-bowl. The mean energy of psi_1 with a small part of psi_2 or of psi_3 in a box.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import near  # noqa: E402


def mean(d, m):
    return (1 + m * m * d * d) / (1 + d * d)


assert near(mean(0.1, 2), 1.030, 5e-4) and near(mean(0.1, 3), 1.079, 5e-4) and near(mean(0.05, 2), 1.0075, 5e-5)
ALT = ("The mean energy in units of E one against delta from minus 0.4 to 0.4. Two bowls touch the red line at 1 in the middle. The black one, with "
       "a part of the state 2, rises to 1.41 at the sides. The grey one, with a part of the state 3, is steeper and leaves the "
       "picture at 1.8. Both are flat near the middle.")


@figure("q2-12-bowl", size=(FULL, 2.6), alt=ALT)
def bowl(c):
    f = ph.Frame(c, (-0.4, 0.4), (0.8, 1.8), box=(0, 0, 7.6, 4.0))
    f.axes(r"\delta", r"\langle E\rangle/E_1", "", "", xticks=(-0.4, -0.2, 0, 0.2, 0.4), yticks=(0.8, 1, 1.2, 1.4, 1.6, 1.8), over=(0.25, 0.25))
    c.segment(f(-0.4, 1), f(0.4, 1), color="accent", width=style.CURVE)
    top = 0.333
    c.path([f(-top + 2 * top * i / 120, mean(-top + 2 * top * i / 120, 3)) for i in range(121)], color="muted", width=style.CURVE)
    c.path(f.fn(lambda d: mean(d, 2)), color="ink", width=style.CURVE)
    c.label(f(0.25, mean(0.25, 2)), r"\psi_1 + \delta\,\psi_2", pos="below right", gap=5)
    c.label(f(-0.3, mean(0.3, 3)), r"\psi_1 + \delta\,\psi_3", pos="above right", color="muted", gap=8)
    c.text(f(-0.3, 1), "the true level", pos="below", color="accent", gap=4)
