"""Q2, Chapter 2, fig:sst-ex-split. The splitting of the lowest pair of two wells of 0.4 nm and 5 eV against the width
of the barrier (exr:sst-read-split), solved by joining the pieces as in _q2_02b.py.
"""

import math
import sys

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02b import Double  # noqa: E402


class Small(Double):
    A, U = 0.4, 5.0


B = (0.2, 0.3, 0.4, 0.5)
SPLIT = [Small(b).split for b in B]
assert [f"{s:.3g}" for s in SPLIT] == ["0.152", "0.0552", "0.0201", "0.00732"]
ALT = ("The splitting in millielectronvolts on a logarithmic scale from 1 to 1000, with lines at 2 and 5 times "
       "each power of ten, against the width of the barrier from 0.1 to 0.6 nanometres. Four dots lie on a "
       "straight line: about 150 at 0.2, 55 at 0.3, 20 at 0.4 and 7 at 0.5.")


@figure("q2-02-ex-split", size=(WIDE, 2.8), alt=ALT)
def ex_split(c):
    g = ph.Frame(c, (0.1, 0.6), (0, 3), box=(0, 0, 7.4, 4.8))
    marks = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]
    g.axes("b", r"\Delta", "nm", "meV", xticks=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6], yticks=[math.log10(m) for m in marks],
           yticklabels=[str(m) for m in marks], over=(0.2, 0.1))
    for b, s in zip(B, SPLIT):
        c.point(g(b, math.log10(1000 * s)), color="accent", r=2.6)
