"""Q2, Chapter 8, fig:hyd-runaway. Solutions for l = 0 that start alike, for five energies near the lowest level.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import nodes, shoot  # noqa: E402

LOW, TOP, END = -0.3, 0.5, 9.0
BASE = -0.42
UPS, DOWNS = (-1.05, -1.01, -1.001), (-0.999, -0.99, -0.95)
RUN = {e: [p for p in shoot(e, end=END, top=3.0)] for e in UPS + DOWNS}
assert abs(nodes(RUN[-0.99])[0] - 4.79) < 0.02 and not nodes(RUN[-1.01]) and abs(nodes(RUN[-0.95])[0] - 3.73) < 0.02
ALT = ("Seven curves of u against rho from 0 to 9. All rise together from zero to a top of 0.37 at 1 and then fall together. The black "
       "curve in the middle, for minus 1, ends in a flat tail. Three curves with less energy leave it one after the other and run "
       "up. Three curves with more energy leave it in the same way and run down through zero.")


@figure("q2-08-runaway", size=(FULL, 2.9), alt=ALT)
def runaway(c):
    g = ph.Frame(c, (0, END), (BASE, TOP), box=(0, 0, 12.4, 5.4))
    g.axes(r"\rho", "u", "", "", xticks=[2, 4, 6, 8], yticks=[-0.2, 0, 0.2, 0.4], over=(0.3, 0.25))
    c.segment(g(0, 0), g(END, 0), color="muted", width=style.CTRL)
    for e in UPS + DOWNS:
        pts = []
        for p in RUN[e][::10]:
            if not LOW <= p[1] <= TOP:
                break
            pts.append(p)
        c.path([g(*p) for p in pts], color="accent", width=style.VECTOR)
        name = {-1.001: "-1.001", -0.999: "-0.999"}.get(e, f"{e:g}")
        c.label(g(*pts[-1]), name, pos="above" if e in UPS else "below", size="footnotesize", color="accent", gap=3)
    c.path([g(i / 50, i / 50 * math.exp(-i / 50)) for i in range(int(50 * END) + 1)], color="ink", width=1.4)
    c.label(g(END, 0), "-1", pos="above left", size="footnotesize", gap=4)
