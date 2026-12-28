"""Q2, Chapter 7, fig:agm-sideways. The chances for L_x in the state with the largest L_z.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import chance  # noqa: E402

ALT = ("Three bar charts against L_x divided by its largest value, from minus 1 to 1. a: three bars with 0.25, 0.5 and 0.25. "
       "b: nine bars that make a hill with the top at 0.27. c: forty-one thin bars that make a narrow hill around zero with the "
       "top at 0.125.")
assert (chance(1, 1), chance(1, 0)) == (0.25, 0.5) and round(chance(4, 0), 2) == 0.27 and round(chance(20, 0), 3) == 0.125


@figure("q2-07-sideways", size=(FULL, 2.0), panels=3, share=True, alt=ALT)
def sideways(*canvases):
    for c, l, top, ticks, w in zip(canvases, (1, 4, 20), (0.55, 0.3, 0.138), ([0, 0.25, 0.5], [0, 0.1, 0.2], [0, 0.05, 0.1]),
                                   (0.16, 0.08, 0.018)):
        g = ph.Frame(c, (-1.35, 1.35), (0, top), box=(0, 0, 3.6, 3.2))
        g.axes(r"L_x/l\hbar", "", "", "", xticks=[-1, 0, 1], yticks=ticks, over=(0.1, 0.06))
        for m in range(-l, l + 1):
            x, p = m / l, chance(l, m)
            if p > 1e-4:
                c.region([g(x - w, 0), g(x + w, 0), g(x + w, p), g(x - w, p)], color="accent", k=0.45, edge=None)
        c.caption = f"$l = {l}$"
