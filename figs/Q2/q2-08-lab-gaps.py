"""Q2, Chapter 8, fig:hyd-lab-gaps. The gaps of the levels 2 and 3 of hydrogen, one point for each measured line.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08b import GAPS, mean  # noqa: E402

SHOW = {m: [r for r in GAPS[m] if r[2] < 0.1] for m in GAPS}
assert [len(SHOW[m]) for m in (2, 3)] == [19, 25]
assert all(0 < v - e < v + e < 0.4 for m in SHOW for _, v, e in SHOW[m])
ALT = ("Two plots with the same scale. The gap in reciprocal centimetres goes from 0 to 0.4, and the level at the other end of the line goes along the bottom. a, for the level 2: "
       "the points scatter between 0.13 and 0.30 about a narrow band at 0.215. b, for the level 3: the points lie between 0.05 and 0.09, close to a band at 0.060. No "
       "point lies at zero or below.")


@figure("q2-08-lab-gaps", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def gaps(*panels):
    for p, m in zip(panels, (2, 3)):
        p.view(-0.75, 4.6, -0.6, 3.8)
        g = ph.Frame(p, (0, 38), (0, 0.4), box=(0, 0, 4.1, 3.3))
        g.axes("n", r"G_2/\mathrm{cm^{-1}}" if m == 2 else r"G_3/\mathrm{cm^{-1}}", "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.1, 0.2, 0.3, 0.4], over=(0.2, 0.25), grid=False)
        v, e = mean([r[1:] for r in GAPS[m]])
        p.path([g(0, v - e), g(38, v - e), g(38, v + e), g(0, v + e)], color=None, width=0, closed=True, fill="accent!45", layer=0)
        rows = SHOW[m]
        g.errorbars([r[0] for r in rows], [r[1] for r in rows], [r[2] for r in rows], color="ink", r=1.4, cap=2.0)
        p.caption = f"the level $n = {m}$"
