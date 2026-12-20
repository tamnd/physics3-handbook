"""M2, Chapter 12, fig:itf-array-pattern. The intensity of N sources in a line, far away, against the phase step phi
from one source to the next, for N = 2, 4 and 8, each divided by its main peak N^2 I_1:
I/(N^2 I_1) = [sin(N phi/2)/(N sin(phi/2))]^2. The main peaks are at phi = 0 and 2 pi; the first zero beside a main
peak is at phi = 2 pi/N (marked); between two main peaks there are N - 1 zeros and N - 2 side peaks. For N = 8 the
first side peak is 0.053 of the main peak."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12e import array_rel

ALT = ("Three graphs one above the other, of intensity divided by its peak value against the phase step phi from "
       "minus pi to 3 pi, for 2, 4 and 8 sources. Each graph has tall main peaks of height 1 at phi equal to 0 and "
       "2 pi. With more sources the main peaks are narrower: the first zero, marked with a dot, is at 2 pi over N. "
       "Between the main peaks there are small side peaks: none for 2 sources, two for 4 and six for 8.")

assert abs(array_rel(1.1294, 8) - 0.0525) < 1e-3


@figure("m2-12-array-pattern", size=(FULL, 3.4), aspect="auto", alt=ALT)
def pattern(c):
    lo, hi = -math.pi, 3 * math.pi
    ticks = [-math.pi, 0, math.pi, 2 * math.pi, 3 * math.pi]
    tl = ["-\\pi", "0", "\\pi", "2\\pi", "3\\pi"]
    for row, N in enumerate((2, 4, 8)):
        y0 = 2.5 - 1.25 * row
        f = ph.Frame(c, (lo, hi), (0, 1), box=(0, y0, 6.2, y0 + 0.85))
        f.axes("\\phi" if row == 2 else "", "I/(N^2 I_1)" if row == 0 else "", xticks=ticks, yticks=[0, 1],
               xticklabels=tl if row == 2 else ["", "", "", "", ""], grid=False, over=(0.2, 0.12))
        f.curve(lambda p: float(array_rel(p, N)), lo, hi, n=1200)
        f.point(2 * math.pi / N, 0, color="ink", r=2.0)
        c.label(f(2 * math.pi / N, 0), "2\\pi/%d" % N, pos="above right", gap=2)
        c.label(f(hi, 0.85), "N = %d" % N, pos="left")
