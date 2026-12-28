"""Q2, Chapter 4, fig:qho-weights. The weights of the levels in the lowest state that was moved by 1, 3 and 6 lengths
x_0, eq:qho-poisson.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04b import poisson  # noqa: E402

CASES = [(1, 6, [0, 2, 4, 6], 0.7, [0, 0.2, 0.4, 0.6]), (3, 14, [0, 5, 10], 0.21, [0, 0.1, 0.2]),
         (6, 36, [0, 10, 20, 30], 0.105, [0, 0.05, 0.1])]
assert [d * d / 2 for d, *_ in CASES] == [0.5, 4.5, 18]
ALT = ("Three panels with upright bars for the levels n. Panel a, moved by 1: the bar at 0 is 0.61 high, the next "
       "ones 0.30 and 0.08. Panel b, moved by 3: a hill of bars from 0 to 12, highest at 4 with 0.19. Panel c, moved "
       "by 6: a wide hill of bars between 6 and 32, highest at 17 and 18 with 0.09.")


@figure("q2-04-weights", size=(FULL, 2.1), panels=3, alt=ALT)
def weights(*panels):
    for c, (d, last, xt, top, yt) in zip(panels, CASES):
        g = ph.Frame(c, (-0.8, last + 0.8), (0, top), box=(0, 0, 2.6, 2.8))
        g.axes("n", "", "", "", xticks=xt, yticks=yt, over=(0.12, 0.1))
        for n in range(last + 1):
            p, w = poisson(d * d / 2, n), 0.38
            c.region([g(n - w, 0), g(n + w, 0), g(n + w, p), g(n - w, p)], color="accent", k=0.4)
        c.caption = rf"$d = {d if d > 1 else ''}x_0$"
