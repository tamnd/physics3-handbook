"""Q2, Chapter 7, fig:agm-two-ladders. The energies l^2 and l(l+1), and the steps between them.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import CO  # noqa: E402

LISTS = ([k * k for k in range(5)], [k * (k + 1) for k in range(5)])
STEPS = [[q - p for p, q in zip(e, e[1:])] for e in LISTS]
assert STEPS == [[1, 3, 5, 7], [2, 4, 6, 8]]
assert all(abs(f / CO[0][1] - s / 2) < 0.001 for (_, f), s in zip(CO, STEPS[1]))
ALT = ("Two ladders of energy levels at the same scale. Picture a: levels at 0, 1, 4, 9 and 16, and red arrows downwards from "
       "each level to the next with the numbers 1, 3, 5 and 7. Picture b: levels at 0, 2, 6, 12 and 20, and red arrows with "
       "the numbers 2, 4, 6 and 8.")


@figure("q2-07-two-ladders", size=(FULL, 2.7), panels=2, share=True, alt=ALT)
def ladders(a, b):
    k = 0.24
    for c, e, s in ((a, LISTS[0], STEPS[0]), (b, LISTS[1], STEPS[1])):
        for l, v in enumerate(e):
            c.segment((0, k * v), (3.6, k * v), color="ink", width=style.VECTOR)
            c.label((0, k * v), str(v), pos="left", size="footnotesize", gap=4)
        for l, d in enumerate(s):
            x = 0.6 + 0.8 * l
            c.arrow((x, k * e[l + 1]), (x, k * e[l]), color="accent", width=style.VECTOR)
            c.label((x, k * (e[l] + e[l + 1]) / 2), str(d), pos="right", size="footnotesize", gap=3)
        c.view(-0.6, 3.9, -0.25, 5.0)
    a.caption, b.caption = r"energies $l^2$", r"energies $l(l + 1)$"
