"""Q2, Chapter 12, fig:vwk-ex-ladders. The first levels of three valleys, each on its own scale.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import near  # noqa: E402

A = [0.5 * e for e in (1.0604, 3.7997, 7.4557, 11.6447, 16.2618)]   # x^4
B = [2 * e for e in (1.0188, 2.3381, 3.2482, 4.0879, 4.8201)]       # |x|
C = [1, 3, 5, 7, 9]                                                 # x^2
assert near(A[4] / A[2], 2.18, 0.005) and near(B[4] / B[2], 1.48, 0.005)
assert near(1.8 ** (4 / 3), 2.19, 0.005) and near(1.8 ** (2 / 3), 1.48, 0.005)
ALT = ("Three ladders of five levels each. Ladder A: 0.53, 1.90, 3.73, 5.82 and 8.13, with steps that grow. Ladder B: 2.04, 4.68, 6.50, 8.18 and "
       "9.64, with steps that shrink. Ladder C: 1.00, 3.00, 5.00, 7.00 and 9.00, with equal steps.")


@figure("q2-12-ex-ladders", size=(0.9 * FULL, 2.6), alt=ALT)
def ladders(c):
    f = ph.Frame(c, (0, 10), (0, 10), box=(0, 0, 8.6, 4.2))
    f.axes("", "E", xticks=(), yticks=range(0, 11, 2), over=(0.1, 0.2))
    for x, name, row in ((1.2, "A", A), (4.2, "B", B), (7.2, "C", C)):
        for e in row:
            c.segment(f(x, e), f(x + 1.3, e), color="accent", width=style.CURVE)
            c.label(f(x + 1.3, e), f"{e + 1e-9:.2f}", pos="right", gap=3)
        c.text(f(x + 0.65, 0), name, pos="below", gap=5)
