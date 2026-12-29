"""Q2, Chapter 8, fig:hyd-ex-momenta. The density of the momentum for three atoms, each divided by its value at zero.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near  # noqa: E402

SIZE = {"A": (2, 0.42, "above right"), "H": (1, 0.55, "above right"), "B": (1 / 3, 1.5, "above right")}
assert [near(1 / (1 + (a * p) ** 2) ** 4, 1 / 16, 9) for a, p in ((2, 0.5), (1, 1), (1 / 3, 3))] == [True] * 3
ALT = ("Three curves against the momentum from 0 to 4, all starting at 1. The curve A falls fastest and passes 0.06 at 0.5. The curve for hydrogen, H, passes the same height at 1. "
       "The curve B is the widest and passes it at 3. A dashed level line is drawn at this height.")


@figure("q2-08-ex-momenta", size=(FULL * 0.8, 2.5), alt=ALT)
def momenta(c):
    c.view(-0.85, 7.6, -0.7, 3.9)
    g = ph.Frame(c, (0, 4), (0, 1.05), box=(0, 0, 6.4, 3.4))
    g.axes(r"p/(\hbar/a_0)", r"\lvert\Phi\rvert^2/\lvert\Phi(0)\rvert^2", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4], yticks=[0.2, 0.4, 0.6, 0.8, 1], over=(0.2, 0.25),
           xticklabels=["0", "", "1", "", "2", "", "3", "", "4"], grid=True)
    c.segment(g(0, 1 / 16), g(4, 1 / 16), color="muted", width=style.CTRL, dash="dashed")
    for name, (a, x, pos) in SIZE.items():
        f = lambda p: 1 / (1 + (a * p) ** 2) ** 4  # noqa: B023, E731
        c.path([g(i / 50, f(i / 50)) for i in range(201)], color="ink", width=style.CURVE)
        c.label(g(x, f(x)), name if name == "H" else rf"\mathrm{{{name}}}", pos=pos, size="footnotesize", gap=2)
