"""Q2, Chapter 4, fig:qho-lab-steps. The ten lowest steps of carbon monoxide (data/Q2/nist-co-levels) against n + 1
with the straight line of least squares, and what is left when the line is taken away.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04b import FIT, STEPS  # noqa: E402

REST = [s - FIT[0] - FIT[1] * (n + 1) for n, s in enumerate(STEPS[:10])]
assert max(abs(r) for r in REST) < 0.45 and REST[0] > 0 > REST[4] and REST[9] > 0
assert [f"{v:.1f}" for v in (REST[0], min(REST), REST[9])] == ["0.4", "-0.3", "0.4"]
ALT = ("Panel a: ten dots, the steps against n plus 1. They fall from 2143 at 1 to 1907 at 10 per centimetre and lie "
       "on a straight line. The line meets the axis on the left at 2169, marked with a circle. Panel b: the rest, "
       "from minus 0.5 to 0.5 per centimetre. The dots lie on a smooth bow: 0.4 at 1, about minus 0.3 in the middle "
       "and 0.4 at 10.")


@figure("q2-04-lab-steps", size=(FULL, 2.8), panels=2, alt=ALT)
def lab_steps(a, b):
    g = ph.Frame(a, (0, 11), (1850, 2200), box=(0, 0, 4.4, 4.0))
    g.axes("n + 1", "", "", r"\mathrm{cm}^{-1}", xticks=[0, 2, 4, 6, 8, 10], yticks=[1900, 2000, 2100, 2200],
           over=(0.12, 0.1))
    a.segment(g(0, FIT[0]), g(11, FIT[0] + 11 * FIT[1]), color="ink", width=style.VECTOR)
    a.circle(g(0, FIT[0]), 0.1, color="ink", width=style.VECTOR)
    h = ph.Frame(b, (0, 11), (-0.5, 0.5), box=(0, 0, 4.4, 4.0))
    h.axes("n + 1", "", "", r"\mathrm{cm}^{-1}", xticks=[0, 2, 4, 6, 8, 10], yticks=[-0.4, -0.2, 0, 0.2, 0.4],
           over=(0.12, 0.1))
    b.segment(h(0, 0), h(11, 0), color="ink", width=style.CTRL)
    for n in range(10):
        a.point(g(n + 1, STEPS[n]), color="accent", r=0.06)
        b.point(h(n + 1, REST[n]), color="accent", r=0.06)
    a.caption, b.caption = "the steps", "the rest"
