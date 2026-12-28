"""Q2, Chapter 8, fig:hyd-ex-curves. Four solutions for l = 0 whose energies are no levels.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import nodes, shoot  # noqa: E402

CASES = [(-1.05, 10, 0), (-0.6, 10, 1), (-0.2, 20, 2), (-0.1112, 50, 2)]
SPAN = (0.75, 0.75, 0.75, 1.3)
ALT = ("Four graphs of u against rho. a, up to 10: one hill, a fall towards zero, and then the curve turns up and leaves at the top. b, up to 10: a hill, "
       "a zero at 2.4, and the curve leaves at the bottom. c, up to 20: a hill, a zero at 2, a trough, a zero at 9, and the curve leaves at the top. "
       "d, up to 50: a hill, a zero at 2, a trough, a zero at 7, a wide hill, a long fall almost to zero at about 33, and then the curve turns up and leaves at the top.")


@figure("q2-08-ex-curves", size=(FULL, 3.6), panels=4, share=False, cols=2, alt=ALT)
def curves(*panels):
    for p, (e, end, k), top in zip(panels, CASES, SPAN):
        run = shoot(e, end=end, top=3.0)
        assert len(nodes(run)) == k
        pts = []
        for q in run[::10]:
            if abs(q[1]) > top:
                break
            pts.append(q)
        assert e != -0.1112 or pts[-1][0] > 25
        assert len(pts) * 10 < len(run)
        p.view(-0.6, 6.3, -0.5, 3.3)
        g = ph.Frame(p, (0, end), (-top, top), box=(0, 0, 5.7, 2.8))
        g.axes(r"\rho", "u", "", "", xticks=[end * i / 5 for i in range(1, 6)], yticks=[], over=(0.25, 0.25), grid=False)
        p.segment(g(0, 0), g(end, 0), color="muted", width=style.CTRL)
        p.path([g(*q) for q in pts], color="accent", width=style.CURVE)
        p.caption = ""
