"""F2, Chapter 2, fig:ins-triangle. The difference of two readings, each rounded to the nearest millimetre.

(a) The error of each end is spread evenly over +-a, a = 0.5 mm: a rectangle of height 1/(2a) = 1 per mm. (b) The
difference of the two errors for 10 000 simulated pairs (numpy, seed 2), as a histogram of 20 bins of 0.1 mm scaled to
a density, and the triangle of half-width 2a = 1 mm and height 1/(2a) = 1 per mm that it approaches. The standard
deviation of the simulated differences is 0.41 mm, against 2a/sqrt(6) = 0.408 mm (asserted to 2 digits).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A = 0.5
AT = 2 * A
N = 10_000
rng = np.random.default_rng(2)
D = rng.uniform(-A, A, N) - rng.uniform(-A, A, N)
EDGES = np.linspace(-AT, AT, 21)
COUNTS, _ = np.histogram(D, EDGES)
DENS = COUNTS / (N * (EDGES[1] - EDGES[0]))
assert round(float(np.std(D, ddof=1)), 2) == round(AT / math.sqrt(6), 2) == 0.41
assert np.all(np.abs(DENS - (1 - np.abs((EDGES[:-1] + EDGES[1:]) / 2)) / AT) < 0.12)


def tri(x):
    return max(0.0, (1 - abs(x) / AT) / AT)


ALT = ("Two graphs at one scale, against the error in millimetres from -1 to 1. (a) A rectangle from -0.5 to 0.5 "
       "with the height 1 per millimetre, labelled each end. (b) A histogram of 20 bars, labelled 10 000 simulated "
       "pairs, highest near 0 and falling off evenly to zero at -1 and +1, with a triangle drawn over it that has "
       "its peak of 1 per millimetre at 0 and its feet at -1 and +1.")


def frame(c):
    f = ph.Frame(c, (-1.2, 1.2), (0, 1.2), box=(0, 0, 2.2, 1.3))
    f.axes("", "", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0.5, 1], grid=False, yat=-1.2, over=0.12)
    c.text(f(0, 0) + (0, -0.27), "error (mm)", pos="below")
    c.text(f(-1.2, 1.2) + (0, 0.12), "density (1/mm)", pos="above right")
    return f


@figure("f2-02-triangular-sum", size=(FULL, 2.1), panels=2, alt=ALT)
def triangular_sum(a, b):
    f = frame(a)
    a.region([f(-A, 0), f(A, 0), f(A, 1 / (2 * A)), f(-A, 1 / (2 * A))], color="accent", k=0.8)
    a.path([f(-1.2, 0), f(-A, 0), f(-A, 1 / (2 * A)), f(A, 1 / (2 * A)), f(A, 0), f(1.2, 0)], color="accent",
           width=style.CURVE)
    a.text(f(0, 1 / (2 * A)) + (0, 0.05), "each end", pos="above")
    a.caption = "one reading"
    g = frame(b)
    for lo, hi, h in zip(EDGES[:-1], EDGES[1:], DENS, strict=True):
        b.path([g(lo, 0), g(hi, 0), g(hi, h), g(lo, h)], color="muted", width=style.CONSTR, closed=True,
               fill=tint("muted", 0.8))
    b.path([g(-1.2, 0), g(-AT, 0), g(0, 1 / AT), g(AT, 0), g(1.2, 0)], color="accent", width=style.CURVE)
    b.text(g(0.45, 1.1), "10 000 simulated pairs", pos="right")
    b.caption = "the difference"
