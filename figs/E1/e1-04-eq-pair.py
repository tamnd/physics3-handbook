"""E1, Chapter 4, fig:pot-eq-pair. Equipotentials and field lines of (a) two equal positive charges, (b) +2q and -q.

k = 1, the charges at x = -1 and x = +1. (a) V at the midpoint is 2 (each charge gives 1/1), where E = 0; the level
V = 2 is drawn, and it crosses itself there. (b) +2 at (-1, 0) and -1 at (1, 0). V = 0 where 2/r1 = 1/r2, so r1 = 2 r2:
a circle (of Apollonius) round -q, with its centre at x = 5/3 and the radius 4/3. Far away the pair looks like one
charge +1, and the equipotentials become circles.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A_CH = [(1.0, (-1.0, 0.0)), (1.0, (1.0, 0.0))]
B_CH = [(2.0, (-1.0, 0.0)), (-1.0, (1.0, 0.0))]
BOX = (-3.2, 3.6, -2.6, 2.6)
A_LEV = [0.9, 1.2, 1.6, 2.0, 2.6, 3.5]
B_LEV = [-1.5, -0.6, 0.0, 0.3, 0.6, 1.0, 1.6, 3.0]
assert abs(ph.potential_at(A_CH, (0, 0)) - 2.0) < 1e-12 and np.allclose(ph.field_at(A_CH, (0, 0)), 0)
assert abs(ph.potential_at(B_CH, (5 / 3 + 4 / 3, 0))) < 1e-12 and abs(ph.potential_at(B_CH, (5 / 3, 4 / 3))) < 1e-12

ALT = ("Two panels. In the first, two equal positive charges: field lines go out from both and bend away from the "
       "middle, and the dashed equipotential through the midpoint crosses itself in an X. In the second, a charge "
       "plus 2q on the left and minus q on the right: some field lines from plus 2q end on minus q and the others go "
       "out to large distances; a closed dashed curve of zero potential surrounds minus q, and far out the dashed "
       "curves are near-circles round the pair.")


@figure("e1-04-eq-pair", size=(FULL, 2.6), panels=2, alt=ALT)
def eq_pair(a, b):
    for c, ch, lev, cap in ((a, A_CH, A_LEV, r"two charges $+q$"), (b, B_CH, B_LEV, r"charges $+2q$ and $-q$")):
        c.view(*BOX)
        curves = ph.equipotentials(c, ch, lev, box=BOX, n=220)
        ph.field_lines(c, ch, n=12, box=BOX, start=0.15)
        if ch is A_CH:                     # the level through the point where E = 0, in ink
            for pts in curves[2.0]:
                c.path(pts, color="ink", width=style.CTRL, dash="dashed")
        c.caption = cap
    a.label((-0.55, -0.55), r"V = 2", pos="below left", size="footnotesize", halo=True)
    b.label((3.0, 0.0), r"V = 0", pos="below right", size="footnotesize", color="mutedtext", halo=True)
