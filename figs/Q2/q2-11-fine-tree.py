"""Q2, Chapter 11, fig:ptb-fine-tree. The levels n = 1, 2, 3 of hydrogen without a correction, with the speed, and with the coupling and the blur.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import A_FINE, near  # noqa: E402

def shift(n, x):
    return -A_FINE / n ** 3 * (x - 3 / (4 * n))


# for each n: the states after the speed (x = 1/(l + 1/2), how many) and after all steps (x = 1/(j + 1/2), how many), and who goes where
TREES = {1: ([(2, 2)], [(1, 2)], [(0, 0)]), 2: ([(2, 2), (2 / 3, 6)], [(1, 4), (0.5, 4)], [(0, 0), (1, 0), (1, 1)]),
         3: ([(2, 2), (2 / 3, 6), (0.4, 10)], [(1, 4), (0.5, 8), (1 / 3, 6)], [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)])}
assert near(shift(2, 2), -147.1, 0.06) and near(shift(2, 2 / 3), -26.4, 0.06) and near(shift(2, 1), -56.6, 0.06) and near(shift(2, 0.5), -11.3, 0.06)
RANGE = {1: (-1000, [0, -200, -400, -600, -800, -1000]), 2: (-200, [0, -40, -80, -120, -160, -200]), 3: (-60, [0, -10, -20, -30, -40, -50, -60])}
ALT = ("Three plots of the shift of a level, for n equal to 1, 2 and 3, each with three columns. n equal to 1: from 0 down to minus 906 micro-electronvolts, and back up to minus 181. n equal "
       "to 2: 8 states at 0, then 2 states at minus 147 and 6 at minus 26, then 4 states at minus 57 and 4 at minus 11. "
       "n equal to 3: 18 states at 0, then 2, 6 and 10 states at minus 47, minus 11 and minus 4, then 4, 8 and 6 states at minus 20, minus 7 and minus 2. "
       "Dashed lines join the levels from step to step.")


@figure("q2-11-fine-tree", size=(FULL, 3.1), panels=3, share=True, alt=ALT)
def tree(*panels):
    for n, p in enumerate(panels, 1):
        low, marks = RANGE[n]
        g = ph.Frame(p, (0, 4.4), (low, 0), box=(0, 0, 3.1, 5.0))
        g.axes("", r"\Delta E\ (\mu\mathrm{eV})", "", "", xticks=(), yticks=marks, over=(0, 0.35), grid=False)
        speed, full, links = TREES[n]
        p.segment(g(0.3, 0), g(1.1, 0), color="muted", width=style.CURVE)
        p.label(g(0.7, 0), str(2 * n * n), pos="below", color="muted", gap=3)
        for x, count in speed:
            y = shift(n, x)
            p.segment(g(1.1, 0), g(1.7, y), color="muted", width=style.CTRL, dash="dashed")
            p.segment(g(1.7, y), g(2.5, y), color="ink", width=style.CURVE)
            p.label(g(2.1, y), str(count), pos="below", gap=3)
        for i, j in links:
            p.segment(g(2.5, shift(n, speed[i][0])), g(3.2, shift(n, full[j][0])), color="muted", width=style.CTRL, dash="dashed")
        for x, count in full:
            y = shift(n, x)
            p.segment(g(3.2, y), g(4.0, y), color="accent", width=style.CURVE)
            p.label(g(4.0, y), str(count), pos="right", color="accent", gap=3)
        p.caption = f"$n = {n}$"
