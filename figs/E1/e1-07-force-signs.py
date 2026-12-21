"""E1, Chapter 7, fig:mag-force-signs. The sign of the force, and two cases with no force.

B points into the page, B = -B z. (a) q > 0, v = v x: F = q v x B = q v B (x cross -z) = q v B y, up. (b) q < 0: down.
(c) v along B (into the page): v x B = 0. (d) v = 0: no force.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_07 import charge, crosses, into

X = np.array([1.0, 0, 0])
Bv = np.array([0, 0, -1.0])
assert np.cross(X, Bv)[1] > 0           # q > 0 moving right: force up

ALT = ("Four panels, each with crosses for a field into the page. In the first, a positive charge moves to the "
       "right, and its force points up. In the second, a negative charge moves to the right, and its force points "
       "down. In the third, a charge moves into the page, along the field, and feels no force. In the fourth, a "
       "charge at rest feels no force.")


def box(c, free=()):
    """The field: crosses on a grid, none on the middle row and column (where the arrows are) and none at the
    points                total        used        free      shared  buff/cache   available
Mem:        24608564     4265736      858056        4092    19898212    20342828
Swap:       33554424     7197488    26356936, beside a label."""
    c.view(-1.0, 1.0, -1.0, 1.0)
    near = lambda x, y: any(abs(x - u) < 0.1 and abs(y - w) < 0.1 for u, w in free)
    crosses(c, -0.8, 0.8, -0.8, 0.8, step=0.4, size=0.05,
            skip=lambda x, y: abs(x) < 0.1 or abs(y) < 0.1 or near(x, y))


@figure("e1-07-force-signs", size=(FULL * 0.9, 1.6), panels=4, share=True, alt=ALT)
def signs(a, b, c, d):
    box(a, [(0.4, 0.8)])
    box(b, [(0.4, -0.8)])
    box(c, [(0.4, 0.4), (-0.4, -0.8), (0.4, -0.8)])
    box(d, [(-0.4, 0.8), (0.4, 0.8), (-0.4, -0.8), (0.4, -0.8)])
    charge(a, (0, 0), 1)
    a.arrow((0.17, 0), (0.75, 0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="below")
    ph.force(a, (0, 0.17), (0, 0.6), r"\mathbf{F}", pos="right")
    a.caption = "positive"
    charge(b, (0, 0), -1)
    b.arrow((0.17, 0), (0.75, 0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    ph.force(b, (0, -0.17), (0, -0.6), r"\mathbf{F}", pos="right")
    b.caption = "negative"
    charge(c, (0, 0), 1)
    into(c, (0.0, 0.42), r=0.08, color="ink")
    c.label((0.08, 0.42), r"\mathbf{v}", pos="right")
    c.label((0, -0.45), r"\mathbf{F} = 0", pos="below")
    c.caption = "along B"
    charge(d, (0, 0), 1)
    d.label((0, 0.45), r"\mathbf{v} = 0", pos="above")
    d.label((0, -0.45), r"\mathbf{F} = 0", pos="below")
    d.caption = "at rest"
