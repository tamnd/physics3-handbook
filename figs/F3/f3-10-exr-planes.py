"""F3, Chapter 10, fig:mtx-exr-planes. Three planes through one line (exr:mtx-planes, part b).

x + y + z = 3, x - y + z = 1 and 2x + 2z = 4. The third row is the sum of the first two, so the rank is 2 and the
planes meet along the line (2 - t, 1, t) (asserted), drawn in the accent.
"""

import numpy as np

from phb.figlib import figure
from phb.figlib import linalg as la

ROWS = [(1, 1, 1, 3), (1, -1, 1, 1), (2, 0, 2, 4)]
M = np.array(ROWS, float)
assert np.linalg.matrix_rank(M[:, :3]) == 2 and np.linalg.matrix_rank(M) == 2
for t in (0.0, 1.0, 2.5):
    assert np.allclose(M[:, :3] @ (2 - t, 1, t), M[:, 3])

ALT = ("A drawing in space of three flat planes inside a light box. The three planes all pass through one "
       "straight line, like the pages of a book that is open, and that line is drawn thick in the accent colour.")


@figure("f3-10-exr-planes", size=(3.6, 2.6), view=(-35, 18), target=(1, 1, 1), alt=ALT)
def planes(c):
    kind = la.planes_meet(c, ROWS, half=1.6, center=(1, 1, 1))
    assert kind == "many"
