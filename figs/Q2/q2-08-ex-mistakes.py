"""Q2, Chapter 8, fig:hyd-ex-mistakes. The gaps of the level 2 in three calculations, each with one mistake.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near  # noqa: E402
from _q2_08b import LINES, RH, RINF, level  # noqa: E402

ROWS = sorted((n, w, air) for m, n, w, air, _ in LINES if m == 2 and 3 <= n < 13)


def ppm(value, r=RH):
    return (value - r / 4) / (r / 4) * 1e6


PLOTS = [([(n, ppm(level(n, w, RINF), RINF)) for n, w, _ in ROWS], (-600, 0), [-600, -400, -200, 0]),
         ([(n, ppm(level(9 if n == 8 else n, w))) for n, w, _ in ROWS], (-15000, 0), [-15000, -10000, -5000, 0]),
         ([(n, ppm(level(n, air))) for n, _, air in ROWS], (0, 300), [0, 100, 200, 300])]
A = [dict(q[0]) for q in PLOTS]
assert len(ROWS) == 10 and near(A[0][5], -450, 0) and near(A[1][8], -13111, 0) and near(A[2][5], 243, 0)
ALT = ("Three plots of the gap in millionths against n from 3 to 12. a: all points lie below zero, from minus 295 at 3 down to minus 519 at 12, and the steps get smaller. "
       "b: all points lie on the zero line except the one at 8, which lies at minus 13000. c: all points lie above zero, from 161 at 3 up to 286 at 12, "
       "and the steps get smaller.")


@figure("q2-08-ex-mistakes", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def mistakes(*panels):
    for p, (pts, ends, marks) in zip(panels, PLOTS):
        p.view(-1.1, 3.95, -0.7, 4.0)
        up = ends[1] == 0
        g = ph.Frame(p, (2, 13), ends, box=(0, 0, 3.4, 3.2))
        g.axes("n", "", "", "", xticks=[4, 8, 12], yticks=marks, over=(0.2, 0.3), grid=True, xticklabels=["", "", ""] if up else None, xat=0)
        for t in (4, 8, 12) if up else ():
            p.label(g(t, 0), str(t), pos="above", size="footnotesize", gap=3, tick=True)
        for n, v in pts:
            p.point(g(n, v), color="accent", r=2.0)
        p.caption = ""
