"""Q1, Chapter 2, fig:fst-bertozzi-beta. v/c of Bertozzi's electrons (data/Q1/bertozzi1964) against K/(m_e c^2)
on a log axis, with Newton's rule sqrt(2K/(m c^2)) and relativity's sqrt(1 - 1/(1 + K/(m c^2))^2).

The program checks the numbers of the alt text: Newton passes v/c = 2 at K/(m c^2) = 2, the points are 0.87, 0.91,
0.96, 0.99 and 1.00, and the point of 1.0 MeV (0.91) lies below the curve of relativity (0.94).
"""

import math

from _q1_01 import log_ticks
from _q1_02 import MEC2, beta_newton, beta_rel, runs

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

RUNS = runs()
XS = [r["K"] / MEC2 for r in RUNS]
BS = [r["beta"] for r in RUNS]
assert [f"{b:.2f}" for b in BS] == ["0.87", "0.91", "0.96", "0.99", "1.00"]
assert f"{beta_rel(XS[1]):.2f}" == "0.94" and BS[1] < beta_rel(XS[1]) - 0.02
assert abs(beta_newton(2.0) - 2.0) < 1e-12
assert all(abs(b - beta_rel(x)) < 0.01 for x, b in zip(XS, BS) if x != XS[1])

ALT = ("A plot of v over c against K over m e c squared, on a log axis from 0.1 to 100. A dashed curve labelled "
       "Newton rises as the square root of 2 K over m c squared and leaves the top of the plot at v over c equal to "
       "2. A solid curve labelled relativity rises and bends over to approach the dashed horizontal line at 1. Five"
       " points from Bertozzi's runs lie on or near the solid curve, at 0.87, 0.91, 0.96, 0.99 and 1.00; the point "
       "at 0.91 lies a little below the curve.")


@figure("q1-02-bertozzi-beta", size=(WIDE, 2.5), alt=ALT)
def bertozzi_beta(c):
    g = ph.Frame(c, (-1, 2), (0, 2), box=(0, 0, 5.0, 2.7))
    c.path([g(-1, 0), g(2, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([g(-1, 0), g(-1, 2) + (0, 0.25)], color="ink", width=style.AXIS, arrow="->")
    log_ticks(c, g, -1, 2, 0, labels={-1: "0.1", 0: "1", 1: "10", 2: "100"})
    for y in (0, 0.5, 1, 1.5, 2):
        c.tick(g(-1, y), (1, 0))
        c.label(g(-1, y), f"{y:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(2, 0) + (0.25, 0), r"K/(m_\mathrm{e}c^2)", pos="right", gap=3)
    c.label(g(-1, 2) + (0, 0.25), r"v/c", pos="right", gap=4)
    c.segment(g(-1, 1), g(2, 1), color="muted", width=style.CTRL, dash="dashed")
    g.curve(lambda u: beta_newton(10 ** u), -1, math.log10(2), color="muted", width=style.VECTOR, dash="dashed")
    c.text(g(math.log10(2), 2) + (0.08, -0.05), "Newton", pos="right", size="footnotesize", color="muted")
    g.curve(lambda u: beta_rel(10 ** u), -1, 2, color="accent", n=400)
    c.text(g(-0.15, beta_rel(10 ** -0.15)) + (0.1, -0.05), "relativity", pos="below right", size="footnotesize",
           color="accent")
    for x, b in zip(XS, BS):
        g.point(math.log10(x), b, color="ink", r=2.4)
