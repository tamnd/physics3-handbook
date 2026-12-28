"""Q2, Chapter 5, fig:brk-bars. The state (psi_1 + psi_2)/sqrt 2 of a particle in a box: its amplitudes for 16 cells, and its
amplitudes for the levels of the box.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import R2  # noqa: E402

def psi(x):
    return math.sin(math.pi * x) + math.sin(2 * math.pi * x)


CELLS = [psi((j + 0.5) / 16) / 4 for j in range(16)]
assert abs(sum(v * v for v in CELLS) - 1) < 1e-12
ALT = ("Picture a: sixteen bars side by side across a box. They follow a curve that rises steeply from zero at "
       "the left wall to a peak of 0.44 near a third of the box, falls through zero at two thirds and stays a "
       "little negative up to the right wall. Picture b: a list for the levels 1 to 6. The bars for 1 and 2 are "
       "0.71 high, and all others are zero.")


@figure("q2-05-bars", size=(FULL, 2.2), panels=2, alt=ALT)
def bars(a, b):
    g = ph.Frame(a, (0, 1), (-0.18, 0.5), box=(0, 0, 4.6, 2.9))
    g.axes("x", "", "a", "", xticks=[0, 0.5, 1], yticks=[-0.1, 0, 0.2, 0.4], over=(0.12, 0.1))
    a.segment(g(0, 0), g(1, 0), color="muted", width=style.CTRL)
    for j, v in enumerate(CELLS):
        x0, x1 = j / 16 + 0.008, j / 16 + 0.0545
        a.region([g(x0, 0), g(x1, 0), g(x1, v), g(x0, v)], color="accent", k=0.6)
    g.curve(lambda x: psi(x) / 4, n=200, color="ink", width=style.VECTOR)
    h = ph.Frame(b, (0.4, 6.6), (0, 0.85), box=(0, 0, 3.4, 2.9))
    h.axes("n", "c_n", "", "", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 0.35, 0.71], over=(0.12, 0.1))
    for n in (1, 2):
        b.region([h(n - 0.3, 0), h(n + 0.3, 0), h(n + 0.3, R2), h(n - 0.3, R2)], color="accent", k=0.6)
    a.caption, b.caption = "for the cells", "for the levels"
