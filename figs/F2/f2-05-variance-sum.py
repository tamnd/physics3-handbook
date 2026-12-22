"""F2, Chapter 5, fig:bdg-variance-sum. Variances add, tested on simulated readings.

The data are simulated: numpy default_rng(20261304) draws 10 000 values of a rectangular input of half-width
0.3 sqrt(3) mm (standard deviation 0.3 mm) and then 10 000 values of a normal input of standard deviation 0.4 mm.
The third panel is their sum. The sample standard deviations come out 0.298, 0.400 and 0.500 mm; the asserts check
the 0.3, 0.4 and 0.500 that the caption prints, the root sum of squares 0.5 and the plain sum 0.7.
"""

import math

import numpy as np

from _f2_04 import steps

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

SEED, N = 20261304, 10000
_rng = np.random.default_rng(SEED)
A = _rng.uniform(-0.3 * math.sqrt(3), 0.3 * math.sqrt(3), N)
B = _rng.normal(0, 0.4, N)
C = A + B
SA, SB, SC = (float(np.std(v, ddof=1)) for v in (A, B, C))
assert round(SA, 1) == 0.3 and round(SB, 1) == 0.4 and round(SC, 3) == 0.500
assert math.hypot(0.3, 0.4) == 0.5 and round(0.3 + 0.4, 1) == 0.7

EDGES = np.linspace(-2.0, 2.0, 81)
WIDTH = EDGES[1] - EDGES[0]
YMAX = 1.35

ALT = ("Three histograms of 10 000 simulated values each, over the same axis from -2 to 2 mm. (a) A flat histogram "
       "from about -0.52 to 0.52 mm, with a band of plus or minus 0.3 mm shaded. (b) A bell-shaped histogram with a "
       "band of plus or minus 0.4 mm shaded. (c) A wider bell-shaped histogram, the sum, with a band of plus or minus "
       "0.500 mm shaded and two dashed lines at plus and minus 0.7 mm.")


def panel(c, v, s, lab, dash=False):
    f = ph.Frame(c, (-2, 2), (0, YMAX), box=(0, 0, 1.45, 1.0))
    f.axes("x", "", "mm", "", xticks=[-2, -1, 0, 1, 2], yticks=[], grid=False, over=0.1)
    c.polygon([f(-s, 0), f(s, 0), f(s, 1.2), f(-s, 1.2)], color=None, width=style.CTRL,
              fill=tint("accent", 0.75))
    h, _ = np.histogram(v, EDGES)
    steps(c, f, EDGES, h / (N * WIDTH), color="muted", k=0.45)
    c.label(f(0, 1.2), lab, pos="above", gap=2, color="accent")
    if dash:
        for x in (-0.7, 0.7):
            c.segment(f(x, 0), f(x, 1.2), color="ink", width=style.CTRL, dash="dashed")
        c.label(f(0.7, 1.0), r"\pm 0.7", pos="right", gap=2)


@figure("f2-05-variance-sum", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def vsum(a, b, c):
    panel(a, A, SA, r"\pm 0.3")
    a.caption = "rectangular"
    panel(b, B, SB, r"\pm 0.4")
    b.caption = "normal"
    panel(c, C, SC, r"\pm 0.500", dash=True)
    c.caption = "the sum"
