"""Q2, Chapter 2, fig:sst-four-points. The states 1, 2 and 4 of a box of 1 nm on a grid of four inner points. In an
empty box the grid states are the true states at the grid points, sin(n pi j/5); the levels are 2 eps (1 - cos(n
pi/5)) (ex:sst-four-points, asserted with the program).
"""

import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import EPS, box  # noqa: E402
from _q2_02b import rung  # noqa: E402

STEP = EPS / 0.2 ** 2
LEVELS = [2 * STEP * (1 - math.cos(n * math.pi / 5)) for n in (1, 2, 3, 4)]
assert [f"{e:.3g}" for e in LEVELS] == ["0.364", "1.32", "2.49", "3.45"]
assert all(abs(rung(n, [0.0] * 4, STEP) - e) < 1e-9 for n, e in enumerate(LEVELS, 1))
ALT = ("Three panels, each a box from 0 to a with a thin wave and six dots at equal distances, the outer two on the "
       "walls. Dashed straight lines join the dots. In panel a the dots follow one arch closely. In panel b they "
       "follow a full wave, a little flattened. In panel c the wave has four bumps, the four inner dots lie above, "
       "below, above and below the axis, and the straight lines cut off much of each bump.")


@figure("q2-02-four-points", size=(FULL, 2.0), panels=3, share=True, alt=ALT)
def four_points(*panels):
    for c, n in zip(panels, (1, 2, 4)):
        g = ph.Frame(c, (0, 1), (-1.75, 1.75), box=(0, 0, 3.8, 2.8))
        g.axes("x", rf"\psi_{n}", "", "", xticks=[], yticks=[], over=(0.12, 0.05), xat=0)
        c.segment(g(1, -1.75), g(1, 1.75), color="ink", width=style.AXIS)
        g.curve(lambda x, n=n: box(n, x), n=241, color="accent")
        dots = [g(j / 5, box(n, j / 5)) for j in range(6)]
        c.path(dots, color="ink", width=style.CTRL, dash="dashed")
        for p in dots:
            c.point(p, color="ink", r=2.3)
        c.caption = ("one bump", "two bumps", "four bumps")[(1, 2, 4).index(n)]
