"""S14, Chapter 1, fig:msr-outlier. A second run of the toy car (made-up readings), with one point that misses.

The points (CAR_T, CAR_X2) have error bars of 0.05 m. The line is the least squares line through the three points at
1 s, 2 s and 4 s. The point at 3 s is 0.30 m above it, six error bars. The hollow point is the position measured again
from a new chalk mark, 1.55 m, which is on the line.
"""

from _s14_01 import CAR_SIGMA, CAR_T, CAR_X2, CAR_X2_AGAIN

from phb.figlib import figure, style
from phb.figlib import physics as ph

GOOD = [0, 1, 3]
FIT = ph.linear_fit([CAR_T[i] for i in GOOD], [CAR_X2[i] for i in GOOD])
MISS = CAR_X2[2] - float(FIT(3.0))
assert abs(MISS - 0.30) < 0.01 and abs(CAR_X2_AGAIN - float(FIT(3.0))) < CAR_SIGMA

ALT = ("A graph of position x in metres from 0 to 2.5 against time t in seconds from 0 to 5. Three points with short "
       "error bars lie on a straight rising line. The point at 3 seconds is far above the line. A hollow point at 3 "
       "seconds sits on the line and is marked 'measured again'.")


@figure("s14-01-outlier", size=(4.8, 2.4), aspect="auto", alt=ALT)
def outlier(c):
    f = ph.Frame(c, (0, 5), (0, 2.5))
    f.axes("t", "x", "s", "m", xticks=range(6), yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
           yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"])
    f.fit_line(FIT, 0, 5, color="accent")
    f.errorbars(CAR_T, CAR_X2, yerr=CAR_SIGMA, r=2.0)
    f.errorbars([3.0], [CAR_X2_AGAIN], yerr=CAR_SIGMA, r=2.2, hollow=True, color="accent")
    c.text(f(3.0, CAR_X2[2]), "first reading", pos="left")
    c.text(f(3.12, CAR_X2_AGAIN - 0.05), "measured again", pos="below right")
