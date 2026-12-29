"""Q2, Chapter 12, fig:vwk-filling. The two orbitals of two atoms with one to four electrons.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import near  # noqa: E402

CASES = ((1, r"\mathrm{H_2^+}"), (2, r"\mathrm{H_2}"), (3, r"\mathrm{He_2^+}"), (4, r"\mathrm{He_2}"))
assert near(sum(n for n, _ in CASES), 10, 0)
ALT = ("Four pairs of levels side by side, each with a lower level psi plus and an upper level psi minus. Arrows stand for electrons with their spin. The "
       "ion of hydrogen has one arrow on the lower level, the hydrogen molecule two opposite ones. The ion of two helium atoms has one "
       "more on the upper level, and two helium atoms have two there.")


@figure("q2-12-filling", size=(FULL, 1.7), alt=ALT)
def filling(c):
    for i, (n, name) in enumerate(CASES):
        x = 2.6 * i
        for y in (0, 1.6):
            c.segment((x, y), (x + 1.5, y), color="ink", width=style.CURVE)
        for k in range(n):
            y, up = 1.6 * (k // 2), k % 2 == 0
            s, h = x + (0.5 if up else 1.0), 0.45
            c.arrow((s, y - h if up else y + h), (s, y + h if up else y - h), color="accent", width=style.VECTOR)
        c.label((x + 0.75, -0.55), name, pos="below", gap=2)
    c.label((-0.1, 0), r"\psi_+", pos="left", gap=3)
    c.label((-0.1, 1.6), r"\psi_-", pos="left", gap=3)
