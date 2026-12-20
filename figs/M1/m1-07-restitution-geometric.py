"""M1, Chapter 7, fig:restitution-geometric. tau_n = 2 e^n t0 with t0 = sqrt(2 h0/g), h0 = 1.00 m, on a log scale
against n = 1..10, for e = 0.80 (the ball of fig:bounce-heights) and e = 0.60."""

import math

from _m1_07 import G, Frame

from phb.figlib import FULL, figure

H0 = 1.0
T0 = math.sqrt(2 * H0 / G)
assert abs(T0 - 0.4515) < 1e-4
N = range(1, 11)


def tau(e, n):
    return 2 * e ** n * T0


assert abs(tau(0.8, 1) - 0.7224) < 1e-4

ALT = ("A graph of the time between bounces, on a log scale with marks at 0.01, 0.1 and 1 second, against the number of the "
       "bounce from 1 to 10. The points for e equal to 0.80 lie on a straight line that falls slowly. The points for "
       "e equal to 0.60 lie on a steeper straight line. Each line has the slope ln e per bounce.")


@figure("m1-07-restitution-geometric", size=(FULL, 2.4), alt=ALT)
def geometric(c):
    f = Frame(c, (0, 10.5), (-2.4, 0.1), (0, 0, 7.6, 3.4))
    f.axes(xlabel=r"n", ylabel=r"\tau_n\ (\mathrm{s})", xticks=tuple(N), yticks=(math.log10(0.01), math.log10(0.1),
           0.0, math.log10(0.02), math.log10(0.05), math.log10(0.2), math.log10(0.5)),
           yticklabels=["0.01", "0.1", "1", "", "", "", ""], xat=-2.4, yat=0, over=0.3)
    for e, col, pos in ((0.8, "series1", "above right"), (0.6, "series2", "below left")):
        pts = [f(n, math.log10(tau(e, n))) for n in N]
        c.curve(pts, color=col, width=0.6)
        for p in pts:
            c.point(p, color=col, r=2.0)
        n0 = 6
        c.label(f(n0, math.log10(tau(e, n0))), rf"e = {e:.2f}", pos=pos, color=col, gap=4, halo=True)
