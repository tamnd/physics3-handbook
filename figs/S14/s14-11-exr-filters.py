"""S14, Chapter 11, fig:drg-exr-filters (exr:drg-filters, made up). The square of the mean terminal speed of stacks of
one to four coffee filters (FL_V of _s14_11c.py) against their mass (FL_MASS, 1.32 g each), with the error bars
2 v_t dv (FL_U), on a grid of 0.5 g by 0.5 m^2/s^2 from the origin. No lines: the problem asks the reader to draw the
best line and the steepest and least steep lines through the origin.
"""

from _s14_11c import FL_MASS, FL_U, FL_V2

from phb.figlib import figure
from phb.figlib import physics as ph

MG = [m * 1e3 for m in FL_MASS]          # g
assert [f"{m:.2f}" for m in MG] == ["1.32", "2.64", "3.96", "5.28"]
X1, Y1 = 6.0, 6.0

ALT = ("A graph of the square of the terminal speed in square metres per square second, from 0 to 6, against the "
       "mass m in grams, from 0 to 6, on a grid. Four dots with error bars sit at 1.32, 2.64, 3.96 and 5.28 g, near "
       "1.3, 2.6, 3.9 and 5.2. The bars grow a little from left to right. No line is drawn.")


@figure("s14-11-exr-filters", size=(4.0, 2.5), aspect="auto", alt=ALT)
def filters(c):
    f = ph.Frame(c, (0, X1), (0, Y1), box=(0, 0, 3.0, 2.0))
    for k in range(1, 12):
        c.path([f(k / 2, 0), f(k / 2, Y1)], color="light", width=0.4)
        c.path([f(0, k / 2), f(X1, k / 2)], color="light", width=0.4)
    f.axes("m", "", "g", "", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 1, 2, 3, 4, 5, 6], grid=False,
           over=(0.12, 0.08))
    c.label(f(0, Y1) + (0, 0.08), r"v_t^2\ (\mathrm{m^2/s^2})", pos="right", gap=4)
    f.errorbars(MG, FL_V2, yerr=FL_U, r=1.8, color="accent")
