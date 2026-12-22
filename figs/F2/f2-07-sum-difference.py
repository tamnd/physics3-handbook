"""F2, Chapter 7, fig:cov-sum-difference. u of the sum and of the difference against r (eq:cov-sum-difference).

u(L_1 + L_2) and u(L_1 - L_2) from _f2_07.u_sum_dif with u(L_1) = 1.418 mm and u(L_2) = 0.971 mm, for r from -1 to 1,
in mm. The sum runs from |u_1 - u_2| = 0.446 mm to u_1 + u_2 = 2.389 mm and the difference the other way; they cross
at r = 0 at sqrt(u_1^2 + u_2^2) = 1.719 mm. Dots at r = R_L = 0.930 mark the tape: 2.348 mm and 0.627 mm. The asserts
check each printed number against the module.
"""

from _f2_07 import R_L, U_DIF, U_L1, U_L2, U_SUM, U_SUM_IND, u_sum_dif

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def s(r):
    return 1000 * u_sum_dif(r)[0]


def d(r):
    return 1000 * u_sum_dif(r)[1]


LO, HI, MID = s(-1), s(1), 1000 * U_SUM_IND
AT_S, AT_D = 1000 * U_SUM, 1000 * U_DIF
assert (f"{1000 * U_L1:.3f}", f"{1000 * U_L2:.3f}") == ("1.418", "0.971")
assert (f"{LO:.3f}", f"{HI:.3f}", f"{MID:.3f}") == ("0.446", "2.389", "1.719")
assert abs(d(1) - LO) < 1e-12 and abs(d(-1) - HI) < 1e-12 and abs(s(0) - d(0)) < 1e-15
assert (f"{R_L:.3f}", f"{AT_S:.3f}", f"{AT_D:.3f}") == ("0.930", "2.348", "0.627")
assert abs(s(R_L) - AT_S) < 1e-12 and abs(d(R_L) - AT_D) < 1e-12

ALT = ("A plot of the standard uncertainty u in mm, from 0 to 2.6, against the correlation coefficient r from -1 to "
       "1. A curve labelled sum rises from 0.446 at r = -1 to 2.389 at r = 1; a curve labelled difference falls from "
       "2.389 to 0.446. They cross at r = 0 at 1.719, marked with a dot. Two dots at r = 0.930 are labelled 2.348 on "
       "the sum and 0.627 on the difference.")


@figure("f2-07-sum-difference", size=(FULL, 2.3), alt=ALT)
def sum_difference(c):
    f = ph.Frame(c, (-1, 1), (0, 2.6), box=(0, 0, 3.6, 2.0))
    f.axes("r", "u", "", "mm", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(0, 0.5, 1, 1.5, 2, 2.5), grid=True, over=0.12)
    f.curve(s, -1, 1, color="accent", width=style.CURVE)
    f.curve(d, -1, 1, color="ink", width=style.CURVE)
    c.label(f(-0.62, s(-0.62)), r"\text{sum}", pos="above left", gap=2, color="accent")
    c.label(f(-0.62, d(-0.62)), r"\text{difference}", pos="above right", gap=2)
    f.point(0, MID, color="ink", r=1.9)
    c.label(f(0, MID), f"{MID:.3f}", pos="below", gap=5)
    f.point(R_L, AT_S, color="accent", r=1.9)
    c.label(f(R_L, AT_S), f"{AT_S:.3f}", pos="above left", gap=3, color="accent")
    f.point(R_L, AT_D, color="ink", r=1.9)
    c.label(f(R_L, AT_D), f"{AT_D:.3f}", pos="above right", gap=3)
    c.label(f(-1, LO), f"{LO:.3f}", pos="below right", gap=3)
    c.label(f(1, HI), f"{HI:.3f}", pos="right", gap=4)
