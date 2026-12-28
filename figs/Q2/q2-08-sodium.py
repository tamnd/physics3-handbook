"""Q2, Chapter 8, fig:hyd-sodium. The densities of 3s, 3p and 3d of hydrogen with the core of sodium, and the levels n = 3.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import inside, near, reduced  # noqa: E402

LOOK = [(0, "ink", "solid"), (1, "accent", "solid"), (2, "accent", "dashed")]
SODIUM = {"3s": -5.139, "3p": -3.035, "3d": -1.522}
ALT = ("a: three curves of the density against the distance from 0 to 28 a. 3s has two small bumps and a large one at 13. 3p has a small bump at 3 and a large one at 12. "
       "3d has only one bump, at 9. A narrow grey band goes from 0 to 1. There 3s has its first small bump, 3p has little and 3d nothing that can be seen. "
       "b: levels in electronvolts. Hydrogen has one line at minus 1.51. Sodium has 3s at minus 5.14, 3p at minus 3.04 and 3d at minus 1.52. An arrow goes from 3p down to 3s.")
S = [inside(3, l, 1) for l in range(3)]
assert near(S[0], 0.010, 3) and near(S[1], 0.001, 3) and S[2] < 1e-4


@figure("q2-08-sodium", size=(FULL, 2.8), panels=2, share=False, alt=ALT)
def sodium(a, b):
    g = ph.Frame(a, (0, 28), (0, 0.125), box=(0, 0, 5.6, 4.0))
    a.region([g(0, 0), g(1, 0), g(1, 0.125), g(0, 0.125)], color="muted", k=0.7)
    g.axes("r/a", r"a\,\lvert u\rvert^2", "", "", xticks=[0, 10, 20], yticks=[0.05, 0.1], over=(0.2, 0.2), grid=False)
    top = {}
    for l, col, dash in LOOK:
        u = reduced(3, l)
        pts = [(i / 20, u(i / 20) ** 2) for i in range(561)]
        top[l] = max(pts, key=lambda q: q[1])
        a.path([g(*q) for q in pts], color=col, width=style.CURVE, dash=dash)
    a.text(g(17.5, reduced(3, 0)(17.5) ** 2), "3s", pos="above right", size="footnotesize", gap=2)
    a.text(g(12.0, reduced(3, 1)(12.0) ** 2), "3p", pos="above right", size="footnotesize", color="accent", gap=2)
    a.text(g(6.0, reduced(3, 2)(6.0) ** 2), "3d", pos="above left", size="footnotesize", color="accent", gap=2)
    h = ph.Frame(b, (0, 5.6), (-5.6, 0), box=(0, 0, 5.0, 4.0))
    b.arrow(h(0, -5.6), h(0, 0) + (0, 0.35), color="ink", width=style.AXIS, layer=0)
    b.label(h(0, 0) + (0, 0.35), r"E/\mathrm{eV}", pos="right", size="footnotesize", gap=4)
    for y in (0, -2, -4):
        b.tick(h(0, y), (1, 0))
        b.label(h(0, y), str(y), pos="left", size="footnotesize", gap=3, tick=True)
    b.segment(h(0.5, -1.511), h(1.9, -1.511), color="ink", width=1.4)
    b.text(h(1.2, -1.511), "3s, 3p, 3d", pos="above", size="footnotesize", gap=3)
    for i, (name, e) in enumerate(SODIUM.items()):
        x = 2.6 + 1.0 * i
        b.segment(h(x, e), h(x + 0.8, e), color="ink", width=1.4)
        b.text(h(x + 0.4, e), name, pos="above", size="footnotesize", gap=3)
    b.arrow(h(3.75, -3.035), h(3.2, -5.09), color="accent", width=style.VECTOR)
    b.text(h(1.2, -5.6), "hydrogen", pos="below", size="footnotesize", gap=4)
    b.text(h(4.0, -5.6), "sodium", pos="below", size="footnotesize", gap=4)
    a.caption, b.caption = "how far out", "the levels"
