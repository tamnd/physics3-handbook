"""S14, Chapter 1, fig:msr-exr-walk. Made-up positions of a walker every 2 s, with error bars of 0.3 m (exr:msr-walk).

The least squares line through the five points has the slope 1.495 m/s (about 1.5 m/s); the figure leaves it out,
because the problem asks the reader to draw it.
"""

from phb.figlib import figure
from phb.figlib import physics as ph

T = [0, 2, 4, 6, 8]
X = [0.1, 2.9, 6.2, 8.8, 12.1]
SIGMA = 0.3
assert abs(ph.linear_fit(T, X).slope - 1.495) < 1e-9

ALT = ("A graph of position x from 0 to 14 metres against time t from 0 to 9 seconds, with a light grid. Five points "
       "with error bars at 0, 2, 4, 6 and 8 seconds rise from about 0 to about 12 metres.")


@figure("s14-01-exr-walk", size=(4.8, 2.4), aspect="auto", alt=ALT)
def walk(c):
    f = ph.Frame(c, (0, 9), (0, 14))
    f.axes("t", "x", "s", "m", xticks=range(0, 10), yticks=range(0, 15, 2))
    f.errorbars(T, X, yerr=SIGMA, r=2.0, color="accent")
