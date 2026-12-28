"""Q2, Chapter 6, fig:cmt-proof. The steps of the proof of the uncertainty relation, with the numbers of two states.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import A, B, act, box, limit, near, pair, product, split  # noqa: E402

S = pair(60)
(MA, DA), (MB, DB) = split(A, S), split(B, S)
Z = sum((complex(p) - MA * s).conjugate() * (q - MB * s) for p, q, s in zip(act(A, S), act(B, S), S))
assert near(DA * DB, product(60), 9) and near(abs(Z), DA * DB, 9) and near(abs(Z.imag), limit(60), 9)
ROWS = [
    (r"\Delta A\,\Delta B", product(60), box(1)),
    (r"\lvert\langle f\vert g\rangle\rvert", abs(Z), 0.5),
    (r"\lvert\operatorname{Im}\langle f\vert g\rangle\rvert", abs(Z.imag), 0.5),
    (r"\frac12\,\lvert\langle[\hat{A}, \hat{B}]\rangle\rvert", limit(60), 0.5),
]
assert [f"{r[1]:.3f}" for r in ROWS] == ["0.781", "0.781", "0.750", "0.750"] and near(math.sqrt(0.75 - 0.1875), 0.75, 9)
SIGN = (r"\ge", r"\ge", "=")
ALT = ("Four lines, one below the other, with the signs greater or equal, greater or equal, and equal between them. The "
       "product of the spreads, the bracket of f and g, its imaginary part, and half of the mean commutator. Beside them "
       "two columns of numbers. Photon: 0.781, 0.781, 0.750, 0.750. Box: 0.568, 0.500, 0.500, 0.500.")


@figure("q2-06-proof", size=(FULL, 2.3), alt=ALT)
def proof(c):
    c.text((5.6, 0.75), "photon", pos="center", size="footnotesize")
    c.text((7.4, 0.75), "box", pos="center", size="footnotesize")
    c.segment((-1.4, 0.45), (8.1, 0.45), color="muted", width=style.AXIS)
    for i, (t, p, q) in enumerate(ROWS):
        y = -0.95 * i
        c.label((0, y), t, pos="center")
        for x, v, old in ((5.6, p, ROWS[i - 1][1]), (7.4, q, ROWS[i - 1][2])):
            c.label((x, y), f"{v:.3f}", pos="center", size="footnotesize", color="accent" if i and old - v > 1e-9 else "ink")
    for i, t in enumerate(SIGN):
        c.label((0, -0.95 * i - 0.475), t, pos="center", size="footnotesize")
        c.text((2.0, -0.95 * i - 0.475), ("step 2: a shadow", "step 3: a short side", "step 4: the commutator")[i], pos="right",
               size="footnotesize")
    c.view(-1.5, 8.2, -3.3, 1.0)
