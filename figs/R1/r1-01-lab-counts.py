"""R1, Chapter 1, fig:gal-lab-counts and ex:gal-lab-speed. Simulated readings of the cable lab, not a measurement:
the counts of 10 000 edges in steps of 8 ns, after the zero of step 6 is taken away. The delay of 49 m of RG-58 is
49 m / (c / 1.5) = 245.2 ns = 30.65 counts; the simulation, with its own random edges, gave 3 800 runs of 30 counts and
6 200 of 31, so the mean is 30.62 counts = 245.0 ns (the numbers of the text). The 0.03 count between the two is
0.25 ns, the delay of 5 cm of cable: the length of 49 m is known only to 5 cm (ex:gal-lab-speed). The scatter of single runs is
sqrt(f (1 - f)) = 0.49 count, about half a count, and the error of the mean of 10 000 runs is 0.005 count = 0.04 ns.
The bars are drawn as tinted regions with an accent edge, and a dashed line marks the mean.
"""

import math

from _r1_01 import COUNT, U_PE

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

N30, N31 = 3800, 6200
N = N30 + N31
MEAN = (30 * N30 + 31 * N31) / N
F = MEAN - 30
assert N == 10000 and round(MEAN, 2) == 30.62 and round(MEAN * COUNT * 1e9, 1) == 245.0
assert round(49 / U_PE / COUNT, 2) == 30.65          # the delay of exactly 49 m
assert abs(49 / U_PE / COUNT - MEAN) * COUNT * U_PE < 0.05   # within the 5 cm of the length
assert round(math.sqrt(F * (1 - F)), 2) == 0.49
assert round(0.5 / math.sqrt(N), 3) == 0.005 and round(0.005 * 8, 2) == 0.04

ALT = ("A bar chart of the number of runs against the count of the board, from 29 to 32. There are no runs at 29 "
       "or 32, 3800 runs at 30 counts and 6200 at 31 counts. A dashed vertical line at 30.62 counts, between the "
       "two bars and closer to 31, marks the mean, 245.0 nanoseconds.")


@figure("r1-01-lab-counts", size=(0.85 * 5.3, 2.4), alt=ALT)
def lab_counts(c):
    f = ph.Frame(c, (28.5, 32.5), (0, 7000), box=(0, 0, 3.0, 1.9))
    f.axes("", "", xticks=[29, 30, 31, 32], yticks=[0, 2000, 4000, 6000], grid=False)
    for k, n in ((30, N30), (31, N31)):
        c.region([f(k - 0.3, 0), f(k + 0.3, 0), f(k + 0.3, n), f(k - 0.3, n)], color="accent", edge="accent")
        c.label(f(k, n), f"{n}", pos="above", color="accent")
    c.segment(f(MEAN, 0), f(MEAN, 6900), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(MEAN, 6900), r"30.62", pos="left", gap=3)
    c.label(f(MEAN, 6900) + (0, -0.22), r"245.0\ \mathrm{ns}", pos="left", gap=3)
    c.text(f(32.5, 0) + (0.3, 0), "count", pos="right", gap=2)
    c.text(f(28.5, 7000) + (-0.1, 0.3), "runs", pos="right", gap=2)
