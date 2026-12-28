"""Q2, Chapter 8, fig:hyd-wells. The effective potential of hydrogen for l = 0 to 3, with its lowest places.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near  # noqa: E402

LOOK = [("ink", "solid"), ("accent", "solid"), ("accent", "dashed"), ("muted", "solid")]
LOW, TOP, END = -1.25, 0.65, 18


def well(r, l):
    return l * (l + 1) / r ** 2 - 2 / r


assert all(near(well(l * (l + 1), l), -1 / (l * (l + 1)), 9) for l in (1, 2, 3))
assert all(well(l * (l + 1) + d, l) > well(l * (l + 1), l) for l in (1, 2, 3) for d in (-0.1, 0.1))
ALT = ("Energy against the distance from 0 to 18, four curves. The curve for l equal to 0 comes up from below at the left and creeps "
       "towards zero. The curves for 1, 2 and 3 fall from the top at the left, go below zero, have a lowest place and creep back towards "
       "zero. The dots at the lowest places lie at 2, 6 and 12. The deepest is at minus one half. A dashed line lies at minus 1, below all three.")


@figure("q2-08-wells", size=(FULL, 2.75), alt=ALT)
def wells(c):
    g = ph.Frame(c, (0, END), (LOW, TOP), box=(0, 0, 12.6, 5.0))
    g.axes(r"\rho", r"\varepsilon", "", "", xticks=[2, 6, 12, 18], yticks=[-1, -0.5, 0, 0.5], over=(0.35, 0.3))
    c.segment(g(0, 0), g(END, 0), color="muted", width=style.CTRL)
    c.segment(g(0, -1), g(END, -1), color="ink", width=style.CTRL, dash="dashed")
    c.text(g(END, -1), "ground state, measured", pos="above left", size="footnotesize", gap=3)
    for l, (col, dash) in enumerate(LOOK):
        pts = [(END * i / 1800, well(END * i / 1800, l)) for i in range(1, 1801)]
        c.path([g(*q) for q in pts if LOW <= q[1] <= TOP], color=col, width=style.CURVE, dash=dash)
        if l:
            c.point(g(l * (l + 1), well(l * (l + 1), l)), color=col, r=2.2)
    c.label(g(2.35, well(2.35, 0)), "l = 0", pos="below right", size="footnotesize", gap=2)
    c.label(g(1.02, well(1.02, 1)), "1", pos="left", size="footnotesize", gap=3)
    c.label(g(2.0, well(2.0, 2)), "2", pos="above right", size="footnotesize", gap=2)
    c.label(g(3.6, well(3.6, 3)), "3", pos="above right", size="footnotesize", gap=2)
