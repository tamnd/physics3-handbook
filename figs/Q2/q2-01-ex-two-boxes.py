"""Q2, Chapter 1, fig:wfn-ex-two-boxes. The density 1/(2a) directly behind two slits of a = 62 nm, centres 272 nm apart,
the numbers of Bach and others (2013).
"""

import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01 import A, D  # noqa: E402

ALT = ("Two flat boxes of the same height on an axis x, the probability density behind slit 1 on the left and slit 2"
       " on the right. Each box is 62 nanometres wide, marked a. Their centres are 272 nanometres apart, marked d. "
       "The density is zero everywhere else.")


@figure("q2-01-ex-two-boxes", size=(WIDE, 1.9), alt=ALT)
def ex_two_boxes(c):
    g = ph.Frame(c, (-230, 230), (0, 1.5), box=(0, 0, 8.6, 2.6))
    g.axes("x", r"|\Psi|^2", "nm", "", xticks=[-200, -100, 0, 100, 200], yticks=[], over=(0.04, 0.05))
    pts = [g(-230, 0)]
    for m, name in ((-D / 2, "1"), (D / 2, "2")):
        lo, hi = m - A / 2, m + A / 2
        c.region([g(lo, 0), g(lo, 1), g(hi, 1), g(hi, 0)], color="accent")
        pts += [g(lo, 0), g(lo, 1), g(hi, 1), g(hi, 0)]
        c.label(g(m, 0.5), name, pos="center")
    c.path(pts + [g(230, 0)], color="accent", width=style.CURVE)
    ph.dimension(c, g(-D / 2, 1), g(D / 2, 1), "d", offset=0.55)
    ph.dimension(c, g(D / 2 - A / 2, 1), g(D / 2 + A / 2, 1), "", offset=0.18)
    x, y = g(D / 2 + A / 2, 1)
    c.label((x, y + 0.18), "a", pos="right", gap=3)
