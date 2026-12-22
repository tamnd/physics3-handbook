"""F3, Chapter 14, fig:fsr-opening. A square wave built from sines, and its line spectrum.

(a) The square wave of amplitude A and its partial sums S_N up to the harmonics N = 1, 3 and 9. (b) The coefficients
b_n = 4A/(n pi) of the odd harmonics up to 15, the line spectrum, with the curve 4/(n pi) (asserted).
"""

import math

import numpy as np
from _f3_14 import coeffs, partial, square

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 2, 801)
NS = (1, 3, 9)
COLS = ("series1", "series2", "series3")
B = [coeffs("square", n)[1] for n in range(1, 16)]
assert abs(B[0] - 1.2732) < 1e-4 and abs(B[2] - 0.4244) < 1e-4 and B[1] == 0.0 and abs(B[14] - 0.0849) < 1e-4

ALT = ("Two panels. (a) A square wave over two periods, jumping between plus A and minus A, in black, and three "
       "smooth curves that approach it: a single sine (blue), the sum up to the third harmonic (orange), and the "
       "sum up to the ninth harmonic (green), which has small wiggles and overshoots near each jump. (b) A line "
       "spectrum: vertical lines at the odd harmonics 1, 3, 5 up to 15, of heights 1.27, 0.42, 0.25 and so on, "
       "falling along a dashed curve 4 over n pi; the even harmonics have no line.")


@figure("f3-14-opening", size=(FULL, 2.4), panels=2, ratios=(1.55, 1.0), share=False, alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (0, 2), (-1.5, 1.5), box=(0, 0, 3.2, 2.1))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(-1, 0, 1), xat=-1.5)
    a.path([f(0, 0), f(2, 0)], color="light", width=style.GRID)
    a.label(f(0, 1.5) + (0, 0.2), r"s/A", pos="right", gap=2)
    a.label(f(2, -1.5) + (0.25, 0), r"t/T", pos="right", gap=2)
    for k in range(4):
        y = 1 if k % 2 == 0 else -1
        a.path([f(k / 2, y), f((k + 1) / 2, y)], color="ink", width=style.CURVE)
        if k:
            a.path([f(k / 2, -1), f(k / 2, 1)], color="ink", width=style.CTRL)
    for N, col in zip(NS, COLS):
        f.curve((T, partial("square", N, T)), color=col, width=style.VECTOR)
    a.label(f(0.25, 4 / math.pi), r"N = 1", pos="above", color="series1", gap=1.5)
    a.label(f(0.62, 1.12), r"3", pos="above", color="series2", gap=1)
    a.label(f(0.95, 1.18), r"9", pos="above", color="series3", gap=1)
    a.caption = "the wave and three partial sums"

    g = ph.Frame(b, (0, 16), (0, 1.4), box=(0, 0, 2.0, 2.1))
    g.axes("", "", xticks=(1, 3, 5, 7, 9, 11, 13, 15), yticks=(0, 0.5, 1))
    b.label(g(0, 1.4) + (0, 0.2), r"b_n/A", pos="right", gap=2)
    b.label(g(16, 0) + (0.25, 0), r"n", pos="right", gap=2)
    g.curve(lambda n: 4 / (n * math.pi), 0.95, 16, color="muted", width=style.CTRL, dash="dashed")
    b.label(g(6.5, 4 / (6.5 * math.pi)) + (0.05, 0.05), r"4/(n\pi)", pos="above right", color="mutedtext", gap=1)
    for n, bn in enumerate(B, start=1):
        if bn:
            b.path([g(n, 0), g(n, bn)], color="ink", width=style.VECTOR)
            b.point(g(n, bn), color="ink", r=1.5)
    b.caption = "the line spectrum"
