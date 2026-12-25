"""A1, Chapter 13, fig:exo-exr-times (exr:exo-lab-times). The residuals of the eight middles of the transits of
HD 209458 b in TESS sector 56 from a straight line t_n = T0 + n P, in minutes, against the number n of the transit.

The times and their uncertainties are those of sims/A1/transit/out/times.csv. As the exercise asks, the line is
fitted by least squares, with equal weights, to the times rounded to 0.00001 d as the exercise gives them.

Numbers checked below: P = 3.524734 d and T0 = 2826.78099 d (the answer); the residuals round to -0.12, 0.14,
-0.03, 0.03, -0.08, 0.10, 0.04 and -0.08 minutes (the solution); the uncertainties lie between 0.08 and 0.09
minutes.
"""

import numpy as np
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

import _a1_13 as s

TAB = s.sim_table("times")
N = np.array([r["n"] for r in TAB], float)
T = np.round(np.array([r["t_btjd"] for r in TAB], float), 5)
SIG = np.array([r["sigma_min"] for r in TAB], float)
P, T0 = np.polyfit(N, T, 1)
assert round(P, 6) == 3.524734 and round(T0, 5) == 2826.78099, (P, T0)
RES = (T - (T0 + N * P)) * 1440
assert [round(float(x), 2) for x in RES] == [-0.12, 0.14, -0.03, 0.03, -0.08, 0.10, 0.04, -0.08], RES
assert 0.08 < SIG.min() and SIG.max() < 0.09

ALT = ("A graph of the residuals of eight transit times, from minus 0.3 to 0.3 minutes, against the number of the "
       "transit from 0 to 7. Each dot has an error bar of about 0.09 minutes. The dots scatter on both sides of the "
       "zero line, the largest at minus 0.12 and plus 0.14 minutes, with no trend.")


@figure("a1-13-exr-times", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def exr_times(c):
    f = ph.Frame(c, (-0.5, 7.5), (-0.3, 0.3), box=(0, 0, 7.6, 3.0))
    f.axes("n", r"t - (T_0 + nP)", "", "min", xticks=list(range(8)), yticks=[-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3],
           grid=True, xat=-0.3)
    c.path([f(-0.5, 0), f(7.5, 0)], color="ink", width=0.5, dash="dashed")
    f.errorbars(N, RES, yerr=SIG, color="accent")
