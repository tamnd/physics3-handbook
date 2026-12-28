"""Q2, Chapter 8, fig:hyd-ladder. The levels of hydrogen up to n = 5 in columns for l, with a break in the axis.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import ER, NAME, near  # noqa: E402

UNIT = 1.45
E = {n: -ER / n ** 2 for n in range(1, 6)}
ALT = ("The levels of hydrogen in five columns for l from 0 to 4, energy upwards. The column for 0 has levels at minus 13.60, minus 3.40, minus 1.51, minus 0.85 "
       "and minus 0.54 electronvolts. The next column begins at minus 3.40, the third at minus 1.51, and so on, always at the same heights. "
       "Each line carries a number: 1 in the first column, then 3, 5, 7 and 9. Three red arrows go from the third column down to the level at minus 3.40 in the second. "
       "Above zero everything is grey. The axis is broken between the lowest level and the others.")
assert [near(E[n], v, 2) for n, v in ((1, -13.60), (2, -3.40), (3, -1.51), (4, -0.85), (5, -0.54))] == [True] * 5


def high(n):
    return -6.2 if n == 1 else UNIT * E[n]


@figure("q2-08-ladder", size=(FULL, 3.5), alt=ALT)
def ladder(c):
    dx, w, left = 2.45, 0.68, -1.3
    c.region([(left, 0), (4 * dx + 1.2, 0), (4 * dx + 1.2, 0.7), (left, 0.7)], color="muted", k=0.72)
    c.segment((left, 0), (4 * dx + 1.2, 0), color="ink", width=style.CTRL, dash="dashed")
    c.segment((left, -6.6), (left, -5.72), color="ink", width=style.AXIS)
    c.arrow((left, -5.52), (left, 1.15), color="ink", width=style.AXIS)
    for y in (-5.72, -5.52):
        c.segment((left - 0.17, y - 0.07), (left + 0.17, y + 0.07), color="ink", width=style.AXIS)
    c.label((left, 1.15), r"E/\mathrm{eV}", pos="left", size="footnotesize", gap=4)
    c.tick((left, 0), (1, 0))
    c.label((left, 0), "0", pos="left", size="footnotesize", gap=3, tick=True)
    for n in E:
        c.tick((left, high(n)), (1, 0))
        c.label((left, high(n)), f"{E[n]:.2f}", pos="left", size="footnotesize", gap=3, tick=True)
        for l in range(n):
            x = l * dx
            c.segment((x - w, high(n)), (x + w, high(n)), color="ink", width=1.3)
            c.label((x + w, high(n)), str(2 * l + 1), pos="right", size="footnotesize", gap=2)
            if n <= 3:
                c.text((x - w, high(n)), NAME[n, l], pos="above right", size="footnotesize", gap=2)
    for i, n in enumerate((3, 4, 5)):
        c.arrow((2 * dx - 0.35 + 0.33 * i, high(n)), (dx + 0.08 + 0.24 * i, high(2) + 0.05), color="accent", width=style.VECTOR)
    for l in range(5):
        c.label((l * dx, 0.7), f"l = {l}" if l == 0 else str(l), pos="above", size="footnotesize", gap=4)
