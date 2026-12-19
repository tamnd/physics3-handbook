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


def box(c):
    c.view(-1.0, 1.0, -1.0, 1.0)
    crosses(c, -0.8, 0.8, -0.8, 0.8, step=0.4, size=0.05, skip=lambda x, y: abs(x) < 0.3 and abs(y) < 0.3)


@figure("e1-07-force-signs", size=(FULL, 1.75), panels=4, share=True, alt=ALT)
def signs(a, b, c, d):
    for k in (a, b, c, d):
        box(k)
    charge(a, (0, 0), 1)
    a.arrow((0.17, 0), (0.75, 0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="below")
    ph.force(a, (0, 0.17), (0, 0.6), r"\mathbf{F}", pos="right")
    a.caption = "positive"
    charge(b, (0, 0), -1)
    b.arrow((0.17, 0), (0.75, 0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    ph.force(b, (0, -0.17), (0, -0.6), r"\mathbf{F}", pos="right")
    b.caption = "negative"
    charge(c, (0, 0), 1)
    into(c, (0.42, 0.42), r=0.08, color="ink")
    c.label((0.5, 0.42), r"\mathbf{v}", pos="right")
    c.label((0, -0.45), r"\mathbf{F} = 0", pos="below")
    c.caption = "along B"
    charge(d, (0, 0), 1)
    d.label((0, 0.45), r"\mathbf{v} = 0", pos="above")
    d.label((0, -0.45), r"\mathbf{F} = 0", pos="below")
    d.caption = "at rest"
