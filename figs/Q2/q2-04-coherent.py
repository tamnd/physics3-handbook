"""Q2, Chapter 4, fig:qho-coherent. The lowest state, moved by 3 x_0 and let go: the densities at five times, and the
density over a full period, seen from above.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04b import hill  # noqa: E402

D = 3.0
SHOTS = [("0", 0), (r"\tfrac18T", 1), (r"\tfrac14T", 2), (r"\tfrac38T", 3), (r"\tfrac12T", 4)]
assert (f"{hill(0, 0):.2f}", f"{D * math.cos(math.pi / 4):.1f}") == ("0.56", "2.1")
ALT = ("Panel a: five lines, one below the other, for the times 0, T/8, T/4, 3T/8 and T/2. On each stands the same "
       "hill, with its top at 3, 2.1, 0, minus 2.1 and minus 3 lengths x 0. A dot on the line marks the ball, always "
       "under the top. Panel b: time runs from 0 to T, the place upwards from minus 5 to 5. A band, dark in its "
       "middle, follows a cosine from 3 down to minus 3 and back to 3, and is equally wide everywhere.")


@figure("q2-04-coherent", size=(FULL, 3.0), panels=2, alt=ALT)
def coherent(a, b):
    g = ph.Frame(a, (-5, 5), (0, 5.2), box=(0, 0, 4.4, 4.6))
    g.axes("x/x_0", "", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[], over=(0.12, 0.0))
    for i, (name, k) in enumerate(SHOTS):
        y, at = 4.2 - i, D * math.cos(k * math.pi / 4)
        a.segment(g(-5, y), g(5, y), color="muted", width=style.CTRL)
        a.curve([g(x, y + 1.35 * hill(x, at)) for x in (-5 + i / 20 for i in range(201))], color="accent")
        a.point(g(at, y), color="ink", r=0.07)
        a.label(g(-5, y), name, pos="left", size="footnotesize")
    h = ph.Frame(b, (0, 1), (-5, 5), box=(0, 0, 4.4, 4.6))
    ts = [i / 80 for i in range(81)]
    for part, k in ((0.05, 0.12), (0.25, 0.3), (0.5, 0.5), (0.8, 0.75)):
        w = math.sqrt(-math.log(part))
        mid = [D * math.cos(2 * math.pi * t) for t in ts]
        b.region([h(t, m + w) for t, m in zip(ts, mid)] + [h(t, m - w) for t, m in zip(ts[::-1], mid[::-1])],
                 color="accent", k=k)
    h.axes("t/T", "x/x_0", "", "", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[-4, -2, 0, 2, 4], over=(0.12, 0.1))
    a.caption, b.caption = "five moments", "a whole period"
