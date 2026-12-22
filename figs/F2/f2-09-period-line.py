"""F2, Chapter 9, fig:lsq-period-line. The six periods of the phone pendulum plotted in two ways (sec:lsq-linear-laws).

(a) The simulated mean periods PE_T against the lengths PE_L, with bars of PE_UT, and the curve T = sqrt(A + B L) of
the weighted fit P: it rises less and less steeply. (b) The squares PE_T2 against PE_L, with bars of PE_UT2, and the
line of P. The asserts check that every bar is smaller than its dot and the numbers of the alt text.
"""

import math

from _f2_09 import PE_L, PE_T, PE_T2, PE_UT, PE_UT2, P

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

X1 = 1.6
BOX = (0, 0, 2.2, 2.0)
assert max(PE_UT) / 3.0 * BOX[3] * 72 < 1.8 and max(PE_UT2) / 7.0 * BOX[3] * 72 < 1.8
assert (f"{PE_T[0]:.3f}", f"{PE_T[-1]:.3f}", f"{PE_T2[0]:.2f}", f"{PE_T2[-1]:.2f}") == ("1.237", "2.521", "1.53",
                                                                                         "6.36")
assert (f"{math.sqrt(P.A):.2f}", f"{math.sqrt(P.at(X1)):.2f}", f"{P.A:.3f}", f"{P.at(X1):.2f}") == ("0.57", "2.60",
                                                                                                 "0.327", "6.76")

ALT = ("Two panels against the length L in m, from 0 to 1.6, each with six dots at L = 0.30, 0.54, 0.78, 1.02, 1.26 "
       "and 1.50 m whose error bars are smaller than the dots. (a) The period T in s, from 0 to 3: the dots rise from "
       "1.237 s to 2.521 s on a curve that starts at 0.57 s at L = 0, rises steeply and then less and less steeply, "
       "to 2.60 s at L = 1.6 m. The word simulated stands in the lower right corner. (b) The square of the period "
       "T^2 in s^2, from 0 to 7: the dots rise from 1.53 to 6.36 s^2 on a straight line from 0.327 s^2 at L = 0 to "
       "6.76 s^2 at L = 1.6 m.")


def periods(c):
    f = ph.Frame(c, (0, X1), (0, 3.0), box=BOX)
    f.axes("L", "T", "m", "s", xticks=(0, 0.4, 0.8, 1.2, 1.6), yticks=(0, 1, 2, 3), grid=False, over=0.12)
    f.curve(lambda x: math.sqrt(P.at(x)), 0, X1, color="accent")
    f.errorbars(PE_L, PE_T, yerr=PE_UT, color="ink", r=1.8, cap=3.0)
    c.label(f(X1, 0.15), r"\text{simulated}", pos="above left", gap=0, color="muted")


def squares(c):
    f = ph.Frame(c, (0, X1), (0, 7.0), box=BOX)
    f.axes("L", "T^2", "m", "s^2", xticks=(0, 0.4, 0.8, 1.2, 1.6), yticks=(0, 2, 4, 6), grid=False, over=0.12)
    f.curve(P.at, 0, X1, color="accent")
    f.errorbars(PE_L, PE_T2, yerr=PE_UT2, color="ink", r=1.8, cap=3.0)


@figure("f2-09-period-line", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1), alt=ALT)
def period_line(a, b):
    periods(a)
    squares(b)
