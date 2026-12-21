"""E1, Chapter 5, fig:cap-fringe-ratio. The capacitance of two long parallel strips of width w at the distance d,
for each unit of length, divided by eps0 w/d, for w/d = 1, 2, 5, 10, 20, 50 and 100. Each dot is computed by the
method of moments (_e1_05.strip_ratio, 400 segments on each strip): 2.12, 1.63, 1.30, 1.17, 1.09, 1.04 and 1.02.
The x axis is log10(w/d)."""

import math

from _e1_05 import strip_ratio

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A graph of the capacitance of two strips divided by epsilon zero A over d, against the width over the gap "
       "on a log scale from 1 to 100. Seven dots joined by straight lines fall from about 2.1 at a width of one gap "
       "to 1.17 at ten gaps and 1.02 at a hundred gaps, close to the dashed line at 1.")

WD = (1, 2, 5, 10, 20, 50, 100)


@figure("e1-05-fringe-ratio", size=(WIDE, 2.2), alt=ALT)
def fringe_ratio(c):
    f = ph.Frame(c, (0, 2), (0.9, 2.2), box=(0, 0, 6.0, 2.8))
    f.axes(r"w/d", r"C\,d/(\varepsilon_0 A)", xticks=[0, 1, 2], xticklabels=["1", "10", "100"],
           yticks=[1.0, 1.5, 2.0], grid=True)
    pts = [(math.log10(x), strip_ratio(x)) for x in WD]
    c.path([f(*p) for p in pts], color="accent", width=0.8)
    for p in pts:
        f.point(*p, color="accent")
    c.path([f(0, 1.0), f(2, 1.0)], color="muted", width=0.6, dash="dashed")
    x, y = pts[3]
    c.label(f(x, y), "1.17", pos="above right")
    x, y = pts[6]
    c.label(f(x, y), "1.02", pos="above")
