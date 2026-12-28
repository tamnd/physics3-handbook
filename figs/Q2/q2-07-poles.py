"""Q2, Chapter 7, fig:agm-poles. Solutions with m = 0 from the north pole to the south pole, for four numbers l.
"""

import os
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import legendre  # noqa: E402

TOP = 1.9
ALT = ("Four curves against the angle theta from 0 to 180 degrees. All start at 1. The curve for l equal to 1 falls to minus 1 at "
       "180 degrees. The curve for 2 falls to minus one half at 90 degrees and rises to 1. The curves for 1.2 and 1.8 are dashed. "
       "They fall at first and then turn upwards. Close to 180 degrees both leave the picture at the top.")


@figure("q2-07-poles", size=(WIDE, 2.6), alt=ALT)
def poles(c):
    g = ph.Frame(c, (0, 180), (-1.2, TOP), box=(0, 0, 7.4, 4.2))
    g.axes(r"\theta", "", "^\\circ", "", xticks=[0, 45, 90, 135, 180], yticks=[-1, 0, 1], over=(0.1, 0.1))
    c.segment(g(0, 0), g(180, 0), color="muted", width=0.5)
    c.segment(g(180, -1.2), g(180, TOP), color="muted", width=0.5, dash="dotted")
    for l in (1, 1.2, 1.8, 2):
        whole = l in (1, 2)
        pts = [(t, p) for t, p in legendre(l) if p < TOP]
        assert whole or max(p for _, p in legendre(l)) > TOP
        c.path([g(t, p) for t, p in pts], color="ink" if whole else "accent", width=1.2, dash="solid" if whole else "dashed")
    for l, t, dy, pos in ((1, 108, 0, "below left"), (2, 62, 0, "below left"), (1.2, 150, 0, "below left"), (1.8, 150, 0, "above left")):
        p = min(legendre(l), key=lambda q: abs(q[0] - t))
        c.label(g(*p), str(l), pos=pos, size="footnotesize", gap=2)
