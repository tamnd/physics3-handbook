"""Q2, Chapter 4, fig:qho-tails. The density of the lowest state with the parts beyond the turning points, and the
chance to find the particle beyond the turning points for the states 0 to 20, by _q2_04.outside.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import outside, state  # noqa: E402

OUT = [outside(n) for n in range(21)]
assert (f"{OUT[0]:.2f}", f"{OUT[1]:.2f}", f"{OUT[20]:.3f}") == ("0.16", "0.11", "0.048")
ALT = ("Panel a: the density of the lowest state, a smooth hill around x = 0. The parts beyond minus 1 and 1 are "
       "shaded. Panel b: dots for the chance against n from 0 to 20. They fall from 0.16 to 0.11 and 0.10, then more "
       "and more slowly to 0.05.")


@figure("q2-04-tails", size=(FULL, 2.4), panels=2, alt=ALT)
def tails(a, b):
    g = ph.Frame(a, (-3, 3), (0, 0.6), box=(0, 0, 4.4, 3.4))
    for s in (-1, 1):
        xs = [s * (1 + 2 * i / 60) for i in range(61)]
        a.region([g(s, 0)] + [g(x, state(0, x) ** 2) for x in xs] + [g(3 * s, 0)], color="accent", k=0.6)
    g.axes("x/x_0", "", "", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.2, 0.4, 0.6], over=(0.12, 0.1))
    g.curve(lambda x: state(0, x) ** 2, n=200, color="accent")
    h = ph.Frame(b, (0, 21), (0, 0.18), box=(0, 0, 4.4, 3.4))
    h.axes("n", r"P_\mathrm{out}", "", "", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.05, 0.1, 0.15], over=(0.12, 0.1))
    for n, p in enumerate(OUT):
        b.point(h(n, p), color="accent", r=2.0)
    a.caption, b.caption = "the lowest state", "the states up to 20"
