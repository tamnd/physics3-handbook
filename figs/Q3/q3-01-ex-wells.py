"""Q3, Chapter 1, fig:sym-ex-wells. The amplitudes of the four states of sharp energy for four wells in a row, in no special order.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import bar, near  # noqa: E402

G = (1 + math.sqrt(5)) / 2


def state(e, odd):
    """Outer amplitude -1/e times the inner one, by the first row of H."""
    s = -1 if odd else 1
    v = (-1 / e, 1, s, -s / e)
    r = math.sqrt(sum(x * x for x in v))
    v = tuple(x / r for x in v)
    image = [-(v[i - 1] if i else 0) - (v[i + 1] if i < 3 else 0) for i in range(4)]
    assert all(abs(a - e * b) < 1e-9 for a, b in zip(image, v, strict=True))
    return v


SHOW = [("A", state(1 - G, True)), ("B", state(G, True)), ("C", state(-G, False)), ("D", state(G - 1, False))]
assert near(G, 1.618, 3) and near(SHOW[2][1][0], 0.372, 3) and near(SHOW[2][1][1], 0.602, 3)
ALT = ("Four pictures, each with four bars on a line. A: the two left bars go up and the two right bars go down, and the outer bars are the longer ones. B: the bars go down, up, down, up, and the "
       "inner ones are longer. C: all four go up, and the inner ones are longer. D: the outer bars go down and the inner ones up, and the outer ones are longer.")


@figure("q3-01-ex-wells", size=(FULL, 1.6), alt=ALT)
def wells(c):
    for i, (name, v) in enumerate(SHOW):
        x0 = 3.6 * i
        c.segment((x0 - 0.45, 0), (x0 + 2.55, 0), color="ink", width=style.AXIS)
        for j, a in enumerate(v):
            bar(c, x0 + 0.7 * j, 0, 1.6 * a, w=0.42, color="accent" if a > 0 else "muted")
        c.text((x0 - 0.3, 1.35), name, pos="center")
    c.view(-0.8, 13.6, -1.2, 1.6)
