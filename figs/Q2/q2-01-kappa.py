"""Q2, Chapter 1, fig:wfn-kappa. The three values of kappa of Sinha and others (2010) with their standard deviations,
from data/Q2/sinha2010/extract/kappa.csv, and the bound 0.01 that the authors give.
"""

import csv
import os

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "../../data/Q2/sinha2010/extract/kappa.csv")) as fh:
    ROWS = list(csv.DictReader(line for line in fh if not line.startswith("#")))
K = [(float(r["kappa"]), float(r["standard_deviation"])) for r in ROWS]
assert K == [(0.0073, 0.0018), (0.0034, 0.0038), (0.0064, 0.0119)]
NAMES = ["laser", "weak laser", "single photons"]
ALT = ("Three measured values of kappa with horizontal error bars, one below the other, on an axis from minus 0.02 "
       "to 0.02. Laser: 0.0073, with a short bar that does not reach zero. Weak laser: 0.0034, with a bar that "
       "reaches just below zero. Single photons: 0.0064, with a long bar from minus 0.006 to 0.018. A grey band "
       "covers minus 0.01 to 0.01, and all three dots lie in it. A dotted line marks zero.")


@figure("q2-01-kappa", size=(WIDE, 2.0), alt=ALT)
def kappa(c):
    g = ph.Frame(c, (-0.02, 0.02), (0, 3), box=(0, 0, 7.0, 2.9))
    c.region([g(-0.01, 0), g(-0.01, 3), g(0.01, 3), g(0.01, 0)], color="muted", k=0.8)
    g.axes(r"\kappa", "", "", "", xticks=[-0.02, -0.01, 0, 0.01, 0.02], yticks=[], over=(0.05, 0.0))
    c.segment(g(0, 0), g(0, 3), color="ink", width=style.CTRL, dash="dotted")
    for k, ((x, u), name) in enumerate(zip(K, NAMES)):
        y = 2.5 - k
        g.errorbars([x], [y], xerr=[u], color="accent", r=2.4)
        c.text(g(-0.02, y), name, pos="left", size="footnotesize", gap=5)
