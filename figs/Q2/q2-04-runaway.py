"""Q2, Chapter 4, fig:qho-runaway. Solutions of eq:qho-unitless that start with the height 1 and the slope 0, for
energies next to 1/2, by _q2_04.shot.
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import shot  # noqa: E402

PAIRS = [(0.45, "dotted"), (0.55, "dotted"), (0.499, "dashed"), (0.501, "dashed"), (0.5, None)]
assert (f"{shot(0.45, 3):.1f}", f"{shot(0.55, 3):.1f}") == ("1.5", "-1.3")
assert abs(shot(0.499, 3.44) - math.exp(-3.44 ** 2 / 2)) > 0.099 > abs(shot(0.499, 3.2) - math.exp(-5.12))
ALT = ("Five curves against x from 0 to 4.5 lengths x 0. All start at 1 and fall together. The dotted pair leaves "
       "near 1.5: the one for 0.45 turns up steeply, the one for 0.55 goes down through zero. The dashed pair, for "
       "0.499 and 0.501, leaves only near 3.4, one up and one down. The solid curve, for 0.5, goes on to zero.")


@figure("q2-04-runaway", size=(FULL, 2.6), alt=ALT)
def runaway(c):
    g = ph.Frame(c, (0, 4.5), (-1.2, 1.4), box=(0, 0, 9.2, 4.3))
    g.axes(r"\xi", "", "", "", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1], over=(0.15, 0.12))
    for eps, dash in PAIRS:
        xs = [i / 100 for i in range(451) if abs(shot(eps, i / 100)) < 1.4 and shot(eps, i / 100) > -1.2]
        g.curve((xs, [shot(eps, x) for x in xs]), color="ink" if dash else "accent", **({"dash": dash} if dash else {}))
    for eps, y in ((0.45, 1.22), (0.499, 1.22), (0.55, -1.05), (0.501, -1.05)):
        x = next(i / 100 for i in range(450) if i > 100 and (shot(eps, i / 100) - y) * (0.5 - eps) > 0)
        c.label(g(x, y), f"{eps}", pos="left", gap=5, size="footnotesize")
