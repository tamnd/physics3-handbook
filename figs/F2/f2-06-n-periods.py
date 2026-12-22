"""F2, Chapter 6, fig:prp-n-periods. The contributions to u_r(g) of the pendulum of _f2_06 (L = 0.800 m with
u(L) = 2 mm, T = 1.794 s) against the number n of periods timed by hand in one run, u_run = sqrt(2) 0.05 s = 0.0707 s.
Both axes are logarithmic, n from 1 to 300, the contributions in percent from 0.02 to 10. The length gives the
level line u(L)/L = 0.25 percent, the period the falling line 2 u_run/(n T), and the combined value
sqrt((u(L)/L)^2 + (2 u_run/(n T))^2), drawn thick, follows the period at small n and the length at large n. A dot
marks the crossing at n = 2 u_run/(T u(L)/L) = 31.5. The asserts check the numbers of the caption.
"""

import math

from _f2_06 import L, N_MIN, REL_L, T, U_L, U_RUN

from _f2_03 import logticks

from phb.figlib import figure, style
from phb.figlib import physics as ph

N0, N1 = 1, 300
Y0, Y1 = 0.02, 10.0
PART_L = 100 * U_L / L


def part_t(n):
    return 100 * 2 * U_RUN / (n * T)


def comb(n):
    return math.hypot(PART_L, part_t(n))


N_X = 2 * U_RUN / (T * REL_L)
assert abs(REL_L - U_L / L) < 1e-12 and (U_L, L) == (0.002, 0.800)
assert round(PART_L, 2) == 0.25 and round(U_RUN, 4) == 0.0707
assert round(N_X, 1) == 31.5 and N_MIN == 32 and abs(part_t(N_X) - PART_L) < 1e-12
assert Y0 < part_t(N1) and comb(N0) < Y1 and comb(N0) / part_t(N0) < 1.001

ALT = ("A graph on logarithmic axes of contributions u_r in percent, from 0.02 to 10, against n from 1 to 300. A "
       "level line at 0.25 is labelled u(L)/L. A line labelled 2u_run/(nT) falls with slope -1 from about 7.9 at "
       "n = 1 to 0.026 at n = 300. A thick curve labelled u_r(g) lies on the falling line at small n, bends near "
       "the crossing and runs along the level line at large n. A dot marks where the two lines cross, labelled "
       "n = 31.5.")


@figure("f2-06-n-periods", size=(4.6, 2.5), alt=ALT)
def n_periods(c):
    lg = math.log10
    f = ph.Frame(c, (0, lg(N1)), (lg(Y0), lg(Y1)), box=(0, 0, 3.3, 2.1))
    f.axes("n", r"u_\mathrm{r}", "", r"\%", xticks=[], yticks=[], grid=False, over=0.15)
    logticks(c, f, (1, 3, 10, 30, 100, 300), "x")
    logticks(c, f, (0.03, 0.1, 0.3, 1, 3, 10), "y")
    f.curve(lambda x: lg(comb(10 ** x)), 0, lg(N1), color="ink", width=1.6 * style.CURVE)
    f.curve(([0, lg(N1)], [lg(PART_L)] * 2), color="series1", width=style.VECTOR)
    f.curve(([0, lg(N1)], [lg(part_t(N0)), lg(part_t(N1))]), color="series2", width=style.VECTOR)
    c.label(f(0.05, lg(PART_L)), r"u(L)/L", pos="below right", color="series1", gap=3)
    c.label(f(lg(4), lg(part_t(4))), r"2u_\mathrm{run}/(nT)", pos="below left", color="series2", gap=3)
    c.label(f(lg(20), lg(comb(20))), r"u_\mathrm{r}(g)", pos="above right", color="ink", gap=4)
    c.point(f(lg(N_X), lg(PART_L)), color="ink", r=2.0)
    c.label(f(lg(N_X), lg(PART_L)), f"n = {N_X:.1f}", pos="below left", gap=4)
