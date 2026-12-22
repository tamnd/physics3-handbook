"""S14, Chapter 1, fig:msr-car-line. Made-up positions of a toy car every second, with a straight line through them.

The four points (CAR_T, CAR_X) have error bars of 0.05 m. The line is the least squares line, slope 0.500 m/s and
intercept 0.045 m; it passes through about 0.30 m at 0.5 s and 2.30 m at 4.5 s, the two hollow points that
ex:msr-slope uses (rise 2.00 m, run 4.0 s, slope 0.50 m/s).
"""

from _s14_01 import CAR_SIGMA, CAR_T, CAR_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

FIT = ph.linear_fit(CAR_T, CAR_X)
assert abs(FIT.slope - 0.500) < 5e-4 and abs(FIT.intercept - 0.045) < 5e-4
assert all(abs(FIT(t) - x) < CAR_SIGMA for t, x in zip(CAR_T, CAR_X))
T_A, T_B = 0.5, 4.5
assert round(float(FIT(T_A)), 1) == 0.3 and round(float(FIT(T_B)), 1) == 2.3

ALT = ("A graph of position x in metres from 0 to 2.5 against time t in seconds from 0 to 5. Four points at 1, 2, 3 "
       "and 4 seconds with short error bars lie on a straight rising line. Two hollow points on the line, at 0.5 s "
       "and 4.5 s, are joined by a dashed run of 4.0 s and a dashed rise of 2.00 m.")


@figure("s14-01-car-line", size=(4.8, 2.4), aspect="auto", alt=ALT)
def car(c):
    f = ph.Frame(c, (0, 5), (0, 2.5))
    f.axes("t", "x", "s", "m", xticks=range(6), yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
           yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"])
    f.fit_line(FIT, 0, 5, color="accent")
    f.errorbars(CAR_T, CAR_X, yerr=CAR_SIGMA, r=2.0)
    xa, xb = float(FIT(T_A)), float(FIT(T_B))
    c.helper(f(T_A, xa), f(T_B, xa))
    c.helper(f(T_B, xa), f(T_B, xb))
    c.label(f((T_A + T_B) / 2, xa), r"\text{run } 4.0\,\mathrm{s}", pos="below")
    c.label(f(T_B, (xa + xb) / 2), r"\text{rise } 2.00\,\mathrm{m}", pos="right")
    f.point(T_A, xa, color="accent", hollow=True, r=2.4)
    f.point(T_B, xb, color="accent", hollow=True, r=2.4)
