"""Q2, Chapter 7, exr:agm-which-box. The three lowest levels of an electron in three boxes, CALCULATED.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import levels  # noqa: E402

BOXES = {"A": (0.9, 0.9, 1.4), "B": (1.3, 1.3, 0.8), "C": (1.1, 1.1, 1.1)}
LEVELS = {n: [(f"{e:.2f}", len(s)) for e, s in levels(b)[:3]] for n, b in BOXES.items()}
assert LEVELS == {"A": [("1.12", 1), ("1.70", 1), ("2.51", 2)], "B": [("1.03", 1), ("1.70", 2), ("2.37", 1)],
                  "C": [("0.93", 1), ("1.86", 3), ("2.80", 3)]}
ALT = ("Three columns of energy levels. Box A: 1.12 with one state, 1.70 with one state, 2.51 with two states. Box B: 1.03 with "
       "one state, 1.70 with two states, 2.37 with one state. Box C: 0.93 with one state, 1.86 with three states, 2.80 with "
       "three states.")


@figure("q2-07-ex-boxes", size=(FULL, 2.4), alt=ALT)
def boxes(c):
    k, d, g = 1.75, 0.46, 0.1
    for j, (name, ls) in enumerate(LEVELS.items()):
        x = 3.3 * j
        for e, n in ls:
            w = n * d + (n - 1) * g
            for i in range(n):
                u = x - w / 2 + i * (d + g)
                c.segment((u, k * float(e)), (u + d, k * float(e)), color="accent", width=style.CURVE)
            c.label((x + 0.85, k * float(e)), e, pos="right", size="footnotesize", gap=2)
        c.text((x, k * 0.72), name, pos="below", size="footnotesize")
