"""Q2, Chapter 1, fig:wfn-three-curves. The counts behind the slits of Bach and others (2013), computed with
eq:wfn-two-slit: one slit, the sum of the two slits, and both slits open, in units of the count at the centre with one
slit open. The dot marks the first dark place at GAP/2 = 0.092 mrad.
"""

import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01 import GAP, both, one  # noqa: E402

ALT = ("Three curves of the count against the angle from minus 0.85 to 0.85 mrad. The dotted curve, one slit, is a "
       "broad hump of the height 1 at the centre. The dashed curve, the sum for the two slits, is the same hump of "
       "the height 2. The solid curve, both slits, swings between 0 and four times the dotted curve. It has the "
       "height 4 at the centre and touches zero at 0.092 mrad, where a dot sits, and again every 0.184 mrad.")


@figure("q2-01-three-curves", size=(FULL, 2.6), alt=ALT)
def three_curves(c):
    g = ph.Frame(c, (-0.85, 0.85), (0, 4), box=(0, 0, 9.6, 3.9))
    g.axes(r"\theta", "P", "mrad", "", xticks=[-0.8, -0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 1, 2, 3, 4],
           over=(0.03, 0.12))
    g.curve(both, n=700, color="series1")
    g.curve(lambda t: 2 * one(t), color="series2", dash="dashed")
    g.curve(one, color="series3", dash="dotted")
    g.point(GAP / 2, 0, color="ink", r=2.2)
    for y, words, color, dash in ((3.7, "both slits", "series1", None), (3.3, "sum", "series2", "dashed"),
                                  (2.9, "one slit", "series3", "dotted")):
        c.path([g(-0.80, y), g(-0.68, y)], color=color, width=style.CURVE, dash=dash or "solid")
        c.text(g(-0.67, y), words, pos="right", size="footnotesize", gap=2, color=color)
