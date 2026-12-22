"""F2, Chapter 6, fig:prp-best-length. The contributions to u_r(g) against the length of a pendulum from 0.2 to 3 m,
with u(L) = 2 mm and one hand timing of 20 periods, u_run = 0.0707 s (_f2_06.rel_pendulum, g = 9.81 m/s^2). Both
axes are logarithmic. The length gives u(L)/L, a line of slope -1; the period 2 u_run/(20 T), with T = 2 pi
sqrt(L/g), a line of slope -1/2; the combined value, drawn thick, lies above both. A dot marks where the two
contributions are equal, L = 0.32 m, and the five lengths of the table (DESIGN_L) are dots on the combined curve. The
asserts check the numbers of the caption and the slopes.
"""

import math

from _f2_06 import DESIGN, DESIGN_L, N_SWING, U_L, U_RUN, rel_pendulum

from _f2_03 import logticks

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1 = 0.2, 3.0
Y0, Y1 = 0.05, 2.0
L_X = (U_L * N_SWING * 2 * math.pi / (2 * U_RUN * math.sqrt(9.81))) ** 2


def part(x, k):
    return 100 * rel_pendulum(x)[k]


lg = math.log10
assert (U_L, N_SWING, round(U_RUN, 4)) == (0.002, 20, 0.0707)
assert round(L_X, 2) == 0.32 and abs(part(L_X, 1) - part(L_X, 2)) < 1e-12
assert round((lg(part(X1, 1)) - lg(part(X0, 1))) / (lg(X1) - lg(X0)), 6) == -1
assert round((lg(part(X1, 2)) - lg(part(X0, 2))) / (lg(X1) - lg(X0)), 6) == -0.5
assert len(DESIGN_L) == 5 and all(DESIGN[i] == rel_pendulum(x) for i, x in enumerate(DESIGN_L))
assert Y0 < min(part(X1, 1), part(X1, 2)) and part(X0, 0) < Y1

ALT = ("A graph on logarithmic axes of contributions u_r in percent, from 0.05 to 2, against the length L from 0.2 "
       "to 3 m. A line labelled u(L)/L falls with slope -1 from 1 at 0.2 m to 0.067 at 3 m. A line labelled "
       "2u_run/(20T) falls with slope -1/2 from about 0.79 to 0.20. The lines cross at a dot labelled 0.32 m. A thick "
       "curve labelled u_r(g) lies above both, from about 1.27 down to 0.21, with five dots on it at 0.25, 0.5, 0.8, "
       "1.5 and 2.5 m.")


@figure("f2-06-best-length", size=(4.6, 2.5), alt=ALT)
def best_length(c):
    f = ph.Frame(c, (lg(X0), lg(X1)), (lg(Y0), lg(Y1)), box=(0, 0, 3.3, 2.1))
    f.axes("L", r"u_\mathrm{r}", "m", r"\%", xticks=[], yticks=[], grid=False, over=0.15)
    logticks(c, f, (0.2, 0.5, 1, 2, 3), "x")
    logticks(c, f, (0.05, 0.1, 0.2, 0.5, 1, 2), "y")
    f.curve(lambda x: lg(part(10 ** x, 0)), lg(X0), lg(X1), color="ink", width=1.6 * style.CURVE)
    p1 = f.curve(lambda x: lg(part(10 ** x, 1)), lg(X0), lg(X1), color="series1", width=style.VECTOR)
    p2 = f.curve(lambda x: lg(part(10 ** x, 2)), lg(X0), lg(X1), color="series2", width=style.VECTOR)
    c.label(p1[-1], r"u(L)/L", pos="right", color="series1", gap=3)
    c.label(p2[-1], r"2u_\mathrm{run}/(20T)", pos="below right", color="series2", gap=3)
    c.label(f(lg(1.5), lg(part(1.5, 0))), r"u_\mathrm{r}(g)", pos="above right", color="ink", gap=5)
    for x in DESIGN_L:
        c.point(f(lg(x), lg(part(x, 0))), color="ink", r=2.0)
    c.point(f(lg(L_X), lg(part(L_X, 1))), color="series1", r=2.0)
    c.label(f(lg(L_X), lg(part(L_X, 1))), f"{L_X:.2f}\\ \\mathrm{{m}}", pos="below left", gap=4)
