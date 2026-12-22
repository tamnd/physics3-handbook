"""Q1, Chapter 4, fig:pho-vision. The probability of seeing a flash, eq:pho-seeing, if the eye needs at least n
absorbed photons, against the mean number a absorbed per flash, on a logarithmic axis, for n = 1, 3, 6 and 9; the
dotted line marks seeing six flashes in ten."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import seeing  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the probability of seeing, from 0 to 1, against the mean number of absorbed photons a, from 0.5 "
       "to 50 on a logarithmic axis. Four S-shaped curves, labelled n = 1, 3, 6 and 9 from left to right, rise "
       "from near 0 to near 1. The curve for n = 1 is the least steep, and the curves become steeper as n grows. "
       "A horizontal dotted line at 0.6 crosses them.")

AT = (0.5, 1, 2, 5, 10, 20, 50)
assert f"{seeing(1, 0.5):.2f}" == "0.39" and seeing(9, 0.5) < 1e-6 and seeing(1, 50) > 0.999


@figure("q1-04-vision", size=(FULL, 2.4), alt=ALT)
def vision(c):
    g = ph.Frame(c, (math.log10(0.5), math.log10(50)), (0, 1), box=(0, 0, 5.0, 2.2))
    g.axes("a", r"P_n", xticks=[math.log10(v) for v in AT], xticklabels=[f"{v:g}" for v in AT],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1])
    c.segment(g(math.log10(0.5), 0.6), g(math.log10(50), 0.6), color="muted", width=style.CTRL, dash="dotted")
    for k, n in enumerate((1, 3, 6, 9)):
        pts = g.curve(lambda u, n=n: seeing(n, 10 ** u), color=f"series{k + 1}", dash=style.SERIES_DASH[k], n=300)
        a_half = next(10 ** (u / 1000) for u in range(-301, 1700) if seeing(n, 10 ** (u / 1000)) >= 0.5)
        pos = "below right" if n in (1, 9) else "above left"
        c.label(g(math.log10(a_half), 0.5), f"n = {n}", pos=pos, gap=3, color=f"series{k + 1}")
        del pts
