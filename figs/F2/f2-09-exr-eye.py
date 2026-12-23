"""F2, Chapter 9, fig:lsq-exr-eye (exr:lsq-eye). Eight simulated points to fit by eye, on graph paper.

The points (EY_X, EY_Y) of _f2_09 with bars of +-EY_U, on a fine grid with a line every 0.2 and a stronger line every
1, so that a reader can lay a ruler on the page and read a slope and an intercept. No line is drawn. The asserts check
the numbers of the exercise and the frame.
"""

from _f2_09 import EY_U, EY_X, EY_Y

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert EY_X == [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0] and EY_U == 0.40
assert [f"{y:.2f}" for y in EY_Y] == ["2.87", "2.73", "3.65", "3.80", "5.83", "5.90", "6.76", "8.08"]
X1, Y1 = 9, 10
assert all(0 < y - EY_U and y + EY_U < Y1 for y in EY_Y)

ALT = ("A plot of y from 0 to 10 against x from 0 to 9 on graph paper, with a fine grid every 0.2 and a stronger "
       "grid every 1. Eight dots at x = 1 to 8, each with a vertical bar of plus or minus 0.40, rise from about 2.9 "
       "at x = 1 to about 8.1 at x = 8; no line is drawn. The word simulated stands in the lower right corner.")


@figure("f2-09-exr-eye", size=(WIDE, 3.2), alt=ALT)
def exr_eye(c):
    f = ph.Frame(c, (0, X1), (0, Y1), box=(0, 0, 3.5, 2.9))
    for k in range(5 * X1 + 1):
        c.path([f(k / 5, 0), f(k / 5, Y1)], color="light", width=0.6 if k % 5 == 0 else 0.25)
    for k in range(5 * Y1 + 1):
        c.path([f(0, k / 5), f(X1, k / 5)], color="light", width=0.6 if k % 5 == 0 else 0.25)
    f.axes("x", "y", "", "", xticks=range(X1 + 1), yticks=range(Y1 + 1), grid=False, over=0.12)
    f.errorbars(EY_X, EY_Y, yerr=EY_U, color="accent", r=1.8, cap=3.0)
    c.label(f(X1, 0.4), r"\text{simulated}", pos="above left", gap=2, color="muted", halo=True)
