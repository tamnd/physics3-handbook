"""Q1, Chapter 5, fig:xry-bragg-orders. The peak B of the Braggs (1913) in three orders, at the chamber angles 23.1,
47.3 and 73.3 degrees: the sine of the glancing angle against the order, with the least-squares line through the
origin, of slope lambda/(2d) = 0.1995, xp:xry-bragg1913."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import BRAGG_ORDERS  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the sine of the glancing angle, from 0 to 0.7, against the order n from 0 to 3.5. Three dots at n "
       "equal to 1, 2 and 3, at 0.200, 0.401 and 0.597, lie on a straight line from the origin labelled slope "
       "0.1995.")

SINES = [math.sin(math.radians(t / 2)) for t in BRAGG_ORDERS]
SLOPE = sum(n * s for n, s in enumerate(SINES, 1)) / 14
assert [f"{s:.3f}" for s in SINES] == ["0.200", "0.401", "0.597"] and f"{SLOPE:.4f}" == "0.1995"


@figure("q1-05-bragg-orders", size=(WIDE, 2.4), alt=ALT)
def bragg_orders(c):
    g = ph.Frame(c, (0, 3.5), (0, 0.7), box=(0, 0, 5.0, 2.6))
    g.axes("n", r"\sin\theta", xticks=[0, 1, 2, 3], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
    g.curve(lambda x: SLOPE * x, 0, 3.5, color="accent", n=2)
    for n, s in enumerate(SINES, 1):
        g.point(n, s, color="ink", r=2.2)
    c.text(g(2.6, SLOPE * 2.6), "slope 0.1995", pos="below right", gap=6)
