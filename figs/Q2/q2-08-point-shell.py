"""Q2, Chapter 8, fig:hyd-point-shell. The ground state: density at a point, chance in a shell, share inside a ball.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near, share  # noqa: E402

CURVES = [(lambda r: math.exp(-2 * r), 1.0, "at a point"), (lambda r: 4 * r * r * math.exp(-2 * r), 0.6, "in a shell"), (share, 1.0, "inside a ball")]
ALT = ("Three graphs against the distance from 0 to 5 a, each with a dotted line at 1. a: the density starts at its largest value 1 at the proton and falls "
       "fast. b: the chance in a shell starts at zero, has its top 0.54 at 1 and falls to almost nothing at 5. c: the share inside a ball starts "
       "at zero, is 0.32 at 1, passes one half at 1.34 and comes close to 1 at 4.")
assert near(CURVES[1][0](1), 0.541, 3) and near(share(1.337), 0.5, 3)


@figure("q2-08-point-shell", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def shell(*panels):
    for p, (f, top, words) in zip(panels, CURVES):
        p.view(-0.75, 4.2, -0.65, 4.25)
        g = ph.Frame(p, (0, 5), (0, top * 1.05), box=(0, 0, 3.7, 3.4))
        g.axes("r/a", "", "", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[0.5, 1] if top == 1 else [0.2, 0.4, 0.6], over=(0.25, 0.3), grid=False)
        p.segment(g(1, 0), g(1, top * 1.05), color="muted", width=style.CTRL, dash="dotted")
        p.path([g(i / 40, f(i / 40)) for i in range(201)], color="accent", width=style.CURVE)
        p.point(g(1, f(1)), color="ink", r=1.8)
        name = {0: r"\lvert\psi\rvert^2/\lvert\psi(0)\rvert^2", 1: r"a\,\lvert u\rvert^2", 2: "P"}[panels.index(p)]
        p.label(g(0, top * 1.05) + (0, 0.3), name, pos="right", size="footnotesize", gap=4)
        p.caption = words
