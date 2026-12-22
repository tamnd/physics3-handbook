"""F3, Chapter 14, fig:fsr-decay. How fast the coefficients fall, and how fast the sums converge.

(a) The size of the coefficients of the three waves against n on log-log axes: the square wave 4/(n pi) and the
sawtooth 2/(n pi) on lines of slope -1, the triangle 8/(n pi)^2 on a line of slope -2. (b) The rms error of S_N, as a
fraction of the rms of the wave, from Parseval's identity: 0.201 and 0.0637 for the square at N = 9 and 99, 0.0127 and
0.00041 for the triangle (asserted). The slopes are -1/2 and -3/2.
"""

import math

import numpy as np
from _f3_14 import coeffs

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MS = {"square": 1.0, "triangle": 1 / 3, "sawtooth": 1 / 3}     # the mean of s^2 over a period, A = 1
COLS = {"square": "series1", "triangle": "series2", "sawtooth": "series3"}
NMAX = 1000


def size(w, n):
    a, b = coeffs(w, n)
    return math.hypot(a, b)


def rel_err(w):
    """The rms error of S_N over the rms of the wave, for N = 1 .. NMAX."""
    p = np.cumsum([size(w, n) ** 2 / 2 for n in range(1, NMAX + 1)])
    return np.sqrt(np.maximum(MS[w] - p, 0) / MS[w])


ERR = {w: rel_err(w) for w in MS}
assert abs(ERR["square"][8] - 0.2010) < 1e-4 and abs(ERR["square"][98] - 0.0637) < 1e-4
assert abs(ERR["triangle"][8] - 0.0127) < 1e-4 and abs(ERR["triangle"][98] - 0.00041) < 1e-5

ALT = ("Two log-log graphs. (a) The size of the coefficients against the harmonic number n from 1 to 50: the dots "
       "of the square wave (blue) and of the sawtooth (green) lie on parallel lines of slope minus 1, and the dots "
       "of the triangle (orange) on a steeper line of slope minus 2. (b) The rms error of the partial sum, as a "
       "fraction of the wave, against N from 1 to 1000: the square and the sawtooth fall slowly, along slope minus "
       "one half, to about 0.02 at N = 1000; the triangle falls fast, along slope minus three halves, to 0.00001.")

LOGN = (0, 1, 2, 3)
LABN = ("1", "10", "100", "1000")


@figure("f3-14-decay", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def decay(a, b):
    f = ph.Frame(a, (0, math.log10(60)), (-3.7, 0.4), box=(0, 0, 2.2, 1.9))
    f.axes("", "", xticks=(0, 1), yticks=(-3, -2, -1, 0), xticklabels=("1", "10"),
           yticklabels=("0.001", "0.01", "0.1", "1"), xat=-3.7)
    a.label(f(0, 0.4) + (0, 0.2), r"\sqrt{a_n^2 + b_n^2}\,/A", pos="right", gap=2)
    a.label(f(math.log10(60), -3.7) + (0.2, 0), r"n", pos="right", gap=2)
    for w in MS:
        for n in range(1, 51):
            s = size(w, n)
            if s > 0:
                a.point(f(math.log10(n), math.log10(s)), color=COLS[w], r=1.3)
    a.label(f(1.55, math.log10(4 / (35 * math.pi))), r"\text{square}", pos="above right", color="series1", gap=2)
    a.label(f(1.55, math.log10(2 / (35 * math.pi))), r"\text{sawtooth}", pos="below", color="series3", gap=3)
    a.label(f(1.0, math.log10(8 / (10 * math.pi) ** 2)), r"\text{triangle}", pos="below left", color="series2", gap=3)
    a.caption = "the coefficients"

    g = ph.Frame(b, (0, 3), (-5.3, 0.3), box=(0, 0, 2.2, 1.9))
    g.axes("", "", xticks=LOGN, yticks=(-5, -4, -3, -2, -1, 0), xticklabels=LABN,
           yticklabels=("10^{-5}", "", "0.001", "", "0.1", "1"), xat=-5.3)
    b.label(g(0, 0.3) + (0, 0.2), r"\text{rms error}", pos="right", gap=2)
    b.label(g(3, -5.3) + (0.2, 0), r"N", pos="right", gap=2)
    Ns = np.arange(1, NMAX + 1)
    for w in MS:
        e = ERR[w]
        keep = e > 0
        g.curve((np.log10(Ns[keep]), np.log10(e[keep])), color=COLS[w], width=style.VECTOR)
    b.label(g(2.2, math.log10(ERR["square"][150])), r"\text{slope }{-1/2}", pos="above right", gap=2)
    b.label(g(1.6, math.log10(ERR["triangle"][40])), r"\text{slope }{-3/2}", pos="above right", gap=2)
    b.caption = r"the error of $S_N$"
