"""Q2, Chapter 5, exr:brk-ellipse. The circle of all arrows of length 1 and its picture under the matrix with the eigenvalues
2 at 30 degrees and 0.5 at 120 degrees.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import act, ket  # noqa: E402

M = ((1.625, 0.375 * math.sqrt(3)), (0.375 * math.sqrt(3), 0.875))
for angle, value in ((30, 2), (120, 0.5)):
    assert all(abs(p - value * q) < 1e-12 for p, q in zip(act(M, ket(angle)), ket(angle)))
ALT = ("A grid with lines at every half. A dashed circle of radius 1 and a solid ellipse have the same centre. A "
       "heavy red arrow leads from the centre to the far end of the ellipse, at 1.73 to the right and 1 up. A "
       "short red arrow leads to its near side, at 0.25 to the left and 0.43 up.")


@figure("q2-05-ex-ellipse", size=(WIDE, 2.35), alt=ALT)
def ex_ellipse(c):
    c.grid(-2, 2, -1.5, 1.5, step=0.5)
    for k in (-2, -1, 1, 2):
        c.label((k, -1.5), str(k), pos="below", size="footnotesize", gap=3)
    for k in (-1, 0, 1):
        c.label((-2, k), str(k), pos="left", size="footnotesize", gap=3)
    c.label((0, -1.5), "0", pos="below", size="footnotesize", gap=3)
    c.path([ket(3 * i) for i in range(120)], color="ink", width=style.AXIS, dash="dashed", closed=True)
    c.path([act(M, ket(3 * i)) for i in range(120)], color="ink", width=style.VECTOR, closed=True)
    for t in (30, 120):
        c.arrow((0, 0), act(M, ket(t)), color="accent", width=style.CURVE)
