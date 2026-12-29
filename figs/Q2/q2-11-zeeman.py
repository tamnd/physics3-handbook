"""Q2, Chapter 11, fig:ptb-zeeman. The six states of 2p in hydrogen against the magnetic field, exact and with the two approximations.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import MU, XI, near, split  # noqa: E402

BS = [1.5 * i / 100 for i in range(101)]
G = {1.5: (4 / 3, XI / 2), 0.5: (2 / 3, -XI)}
assert near(XI / MU, 0.52, 3e-3) and near(split(1e-4)[0.5][1] - XI / 2, 1 / 3 * 2 * MU * 1e-4, 1e-5) and near(split(1e-4)[0.5][0] + XI, 1 / 3 * MU * 1e-4, 1e-5)
ALT = ("Six black curves for the energy against the magnetic field from 0 to 1.5 tesla. At the left four of them start at 15 micro-electronvolts and two at "
       "minus 30. At the right they end at 189, 91, minus 9, minus 19, minus 93 and minus 159. The top one and the bottom one are straight. Short "
       "red dashed lines touch the curves at the left end and at the right end. An upright dashed line stands at 0.52 tesla.")


@figure("q2-11-zeeman", size=(FULL, 3.4), alt=ALT)
def zeeman(c):
    g = ph.Frame(c, (0, 1.5), (-200, 200), box=(0, 0, 8.4, 5.4))
    g.axes("B", r"\Delta E\ (\mu\mathrm{eV})", "T", "", xticks=(0, 0.5, 1.0, 1.5), xticklabels=["0", "0.5", "1", "1.5"],
           yticks=(-200, -100, 0, 100, 200), over=(1.5, 0.25))
    c.segment(g(XI / MU, -200), g(XI / MU, 200), color="muted", width=style.CTRL, dash="dashed")
    rows = [[(b, split(b)[m]) for b in BS] for m in (1.5, -1.5)] + [[(b, split(b)[m][i]) for b in BS] for m in (0.5, -0.5) for i in (0, 1)]
    for r in rows:
        c.path([g(*q) for q in r], color="ink", width=style.CURVE)
    for j, (gj, e) in G.items():
        for m in (j - i for i in range(int(2 * j) + 1)):
            if m not in (1.5, -1.5):
                c.segment(g(0, e), g(0.36, e + gj * m * MU * 0.36), color="accent", width=style.CURVE, dash="dashed")
    for ml in (1, 0, -1):
        for ms in (0.5, -0.5):
            if ml * ms != 0.5:
                y = [(ml + 2 * ms) * MU * b + XI * ml * ms for b in (0.95, 1.5)]
                c.segment(g(0.95, y[0]), g(1.5, y[1]), color="accent", width=style.CURVE, dash="dashed")
    for y, words in ((188.7, r"m_j = \frac32"), (91.1, r"m_j = \frac12"), (-14.3, r"m_j = \pm\frac12"), (-92.7, r"m_j = -\frac12"), (-158.5, r"m_j = -\frac32")):
        c.label(g(1.5, y), words, pos="right", gap=5)
