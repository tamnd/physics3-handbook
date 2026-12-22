"""S14, Chapter 1, fig:msr-exr-outlier. Made-up positions of a toy car every second (exr:msr-outlier).

Four points lie on the line x = 0.80 m/s * t; the point at 4 s, 3.9 m, is 0.7 m above it, seven error bars of 0.1 m.
The figure draws no line, because the problem asks the reader to find it.
"""

from phb.figlib import figure
from phb.figlib import physics as ph

T = [1, 2, 3, 4, 5]
X = [0.8, 1.6, 2.4, 3.9, 4.0]
SIGMA = 0.1
assert all(abs(x - 0.8 * t) < 1e-9 for t, x in zip(T, X) if t != 4) and abs(X[3] - 0.8 * 4 - 0.7) < 1e-9

ALT = ("A graph of position x from 0 to 5 metres against time t from 0 to 6 seconds, with a light grid. Five points "
       "with error bars at 1, 2, 3, 4 and 5 seconds. Four of them lie in a straight rising row; the point at 4 "
       "seconds is well above it.")


@figure("s14-01-exr-outlier", size=(4.8, 2.4), aspect="auto", alt=ALT)
def outlier(c):
    f = ph.Frame(c, (0, 6), (0, 5))
    f.axes("t", "x", "s", "m", xticks=range(0, 7), yticks=range(0, 6))
    f.errorbars(T, X, yerr=SIGMA, r=2.0, color="accent")
