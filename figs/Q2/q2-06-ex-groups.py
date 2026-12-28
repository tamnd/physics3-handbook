"""Q2, Chapter 6, exr:cmt-groups. Reports of six groups on the spreads of place and momentum. INVENTED numbers.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import HBAR, box, near  # noqa: E402

R = {"A": (0.1, 5.3), "B": (0.2, 1.5), "C": (0.5, 4.0), "D": (1.0, 0.6), "E": (2.0, 0.88), "F": (3.0, 0.17)}
P = {k: x * p * 1e-34 / HBAR for k, (x, p) in R.items()}
assert near(P["A"], 0.50, 2) and P["B"] < 0.3 and near(P["D"], box(1), 2) and near(P["E"], box(2), 2) and near(P["F"], 0.48, 2)
ALT = ("A graph with equal factors on both axes, from 0.05 to 5 nanometres and from 0.1 to 10 units of momentum. Six points "
       "with error bars. A: 0.1 and 5.3. B: 0.2 and 1.5. C: 0.5 and 4. D: 1.0 and 0.6. E: 2.0 and 0.88. F: 3.0 and 0.17.")


@figure("q2-06-ex-groups", size=(WIDE, 2.9), alt=ALT)
def groups(c):
    lg = math.log10
    g = ph.Frame(c, (lg(0.05), lg(5)), (-1, 1), box=(0, 0, 7.0, 4.6))
    xs, ys = (0.05, 0.1, 0.2, 0.5, 1, 2, 5), (0.1, 0.2, 0.5, 1, 2, 5, 10)
    g.axes(r"\Delta x", r"\Delta p", "nm", r"10^{-25}\,kg\,m/s", xticks=[lg(x) for x in xs], yticks=[lg(y) for y in ys],
           xticklabels=[f"{x:g}" for x in xs], yticklabels=[f"{y:g}" for y in ys], over=(0.12, 0.1))
    for k, (x, p) in R.items():
        c.segment(g(lg(x * 0.9), lg(p)), g(lg(x * 1.1), lg(p)), color="ink", width=style.CTRL)
        c.segment(g(lg(x), lg(p * 0.9)), g(lg(x), lg(p * 1.1)), color="ink", width=style.CTRL)
        g.point(lg(x), lg(p), color="accent")
        c.text(g(lg(x), lg(p)), k, pos="above right", size="footnotesize", gap=4)
