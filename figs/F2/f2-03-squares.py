"""F2, Chapter 3, fig:rep-squares. The sum of squared deviations S(c) for five simulated timings.

The five are the first five timings of the text (_f2_03.ONE): 1.76, 1.74, 1.75, 1.81 and 1.59 s, with the mean
1.73 s. (a) The timings on a line, a trial value c = 1.80 s as a vertical line, and each squared deviation drawn as a
square on the distance from the timing to c, at the scale of the line. (b) S(c) from 1.60 s to 1.86 s: the parabola
S(qbar) + 5 (c - qbar)^2 of eq:rep-squares, checked here against the direct sum, with its lowest point at the mean
and a dot at the trial value of (a).
"""

import numpy as np

from _f2_03 import ONE

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

Q = np.array(ONE[:5])
N = Q.size
QBAR = float(Q.mean())
SMIN = float(((Q - QBAR) ** 2).sum())
C_TRIAL = 1.80


def S(c):
    return float(((Q - c) ** 2).sum())


assert round(QBAR, 2) == 1.73 and round(SMIN, 4) == 0.0274
for _c in np.linspace(1.6, 1.86, 27):
    assert abs(S(_c) - (SMIN + N * (_c - QBAR) ** 2)) < 1e-12

ALT = ("Simulated data, in two panels. (a) A horizontal time axis from 1.55 s to 1.85 s with five dots for the "
       "timings, at 1.59, 1.74, 1.75, 1.76 and 1.81 s, and a vertical line at a trial value c = 1.80 s. Above each "
       "dot stands a square whose side runs along the axis from the dot to the line: a large square for 1.59 s, "
       "small ones for the others. (b) The sum S of the squared deviations, in square seconds, against c from "
       "1.60 s to 1.86 s: a parabola with its lowest point at the mean, 1.73 s, marked, and a dot on the curve at "
       "c = 1.80 s.")


@figure("f2-03-squares", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def squares(a, b):
    f = ph.Frame(a, (1.55, 1.85), (0, 0.3), box=(0, 0, 2.4, 2.4))     # one scale on both axes: squares are square
    f.axes("q", "", "s", "", xticks=(1.6, 1.7, 1.8), yticks=[], grid=False, over=0.1)
    for q in Q:
        x0, x1 = sorted((float(q), C_TRIAL))
        a.polygon([f(x0, 0), f(x1, 0), f(x1, x1 - x0), f(x0, x1 - x0)], color="accent", width=style.CTRL,
                  fill=tint("accent", 0.85))
    for q in Q:
        f.point(float(q), 0, r=2.0)
    a.segment(f(C_TRIAL, 0), f(C_TRIAL, 0.28), color="ink", width=style.VECTOR)
    a.label(f(C_TRIAL, 0.28), "c", pos="above")
    a.caption = "squared deviations"
    g = ph.Frame(b, (1.6, 1.86), (0, 0.12), box=(0, 0, 2.4, 1.6))
    g.axes("c", "S", "s", r"s^2", xticks=(1.6, 1.7, 1.8), yticks=(0, 0.05, 0.1), grid=False, over=0.1)
    g.curve(S, 1.6, 1.86)
    b.helper(g(QBAR, 0), g(QBAR, SMIN))
    g.point(QBAR, SMIN, r=2.2)
    b.label(g(QBAR, 0), r"\bar{q}", pos="above right", gap=3)
    g.point(C_TRIAL, S(C_TRIAL), r=2.2, hollow=True)
    b.label(g(C_TRIAL, S(C_TRIAL)), "c", pos="left", gap=4)
    b.caption = "the sum S(c)"
