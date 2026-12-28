"""Q2, Chapter 5, fig:brk-box-momentum. The density of the momentum in the lowest state of a box.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

def density(q):
    """In units of the width over hbar, for q = p a / (pi hbar)."""
    if abs(abs(q) - 1) < 1e-6:
        return 1 / (4 * math.pi)
    return 4 * math.cos(math.pi * q / 2) ** 2 / (math.pi ** 3 * (1 - q * q) ** 2)


def share(q, n=4000):
    return sum(density(-q + (i + 0.5) * 2 * q / n) for i in range(n)) * 2 * q / n * math.pi


assert near(density(0), 0.129, 3) and near(density(1), 0.0796, 4) and near(share(1), 0.698, 3) and near(share(3), 0.995, 3)
ALT = ("One smooth hump over the momentum, highest at zero with 0.129. Two dashed lines stand at plus and minus 1, where "
       "the curve still has the height 0.08. At plus and minus 3 the curve reaches zero. Beyond, two tiny bumps can "
       "hardly be seen.")


@figure("q2-05-box-momentum", size=(WIDE, 2.3), alt=ALT)
def box_momentum(c):
    g = ph.Frame(c, (-5, 5), (0, 0.145), box=(0, 0, 6.2, 3.1))
    n = 60
    c.region([g(-1, 0)] + [g(-1 + 2 * i / n, density(-1 + 2 * i / n)) for i in range(n + 1)] + [g(1, 0)], color="accent", k=0.85)
    for q in (-1, 1):
        c.segment(g(q, 0), g(q, 0.13), color="muted", width=style.CTRL, dash="dashed")
    g.axes(r"pa/\pi\hbar", r"|\Phi|^2\hbar/a", "", "", xticks=range(-5, 6), yticks=[0, 0.05, 0.1], over=(0.12, 0.1))
    g.curve(density, n=200, color="accent")
    c.label(g(0, 0.045), r"70\,\%", pos="center", size="footnotesize")
