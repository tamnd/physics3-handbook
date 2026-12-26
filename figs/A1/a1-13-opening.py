"""A1, Chapter 13, fig:exo-opening. The light of HD 209458 over 28 days of TESS, with the transits of HD 209458 b,
and the same means folded onto one period.

Data: data/A1/tess-hot-jupiter, the light curve of sector 56 at a cadence of 2 minutes (ricker2015), the points of
quality 0, divided by their median. The top shows the means of 30-minute bins of time against the days since BTJD
2825; the bottom shows the same means against the time from the nearest middle of a transit, in hours. The period
and the first middle come from the data alone (tess_ephemeris of _a1_13.py: the light-weighted middle of each of the
eight transits, and a straight line through them).

Numbers checked below: 18791 points from BTJD 2825.26 to 2853.14, 27.9 days (the caption: 28 days); eight transits;
P from 3.5245 to 3.5250 days (the caption: 3.52 days); the deepest 30-minute mean lies 1.55 to 1.70 percent
below 1.
"""

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

T, F = s.tess()
assert len(T) == 18791 and abs(T[0] - 2825.26) < 0.01 and abs(T[-1] - 2853.14) < 0.01
assert abs((T[-1] - T[0]) - 27.9) < 0.05
E = s.tess_ephemeris(T, F)
assert len(E["mids"]) == 8 and 3.5245 < E["P"] < 3.5250, E["P"]
T_START = 2825.0
EDGES = np.arange(T_START, 2853.5 + 1e-9, 1 / 48)
TM, FM = s.means(T, F, EDGES)
assert 0.0155 < 1 - FM.min() < 0.0170, FM.min()
PH = (TM - E["T0"] + E["P"] / 2) % E["P"] - E["P"] / 2          # days from the nearest middle
HOURS = PH * 24
SEL = np.abs(HOURS) <= 5
YR = (0.982, 1.004)
YT = [0.985, 0.990, 0.995, 1.000]
YL = ["0.985", "0.990", "0.995", "1.000"]

ALT = ("Two graphs of the light of the star HD 209458 measured by the TESS satellite, as a share of its usual "
       "level, from 0.982 to 1.004. Top: over 28 days the dots of 30-minute means lie on a level band at 1.000, "
       "and eight times, every 3.52 days, they drop for about three hours to near 0.984. Bottom: the same dots "
       "plotted against the time from the middle of the nearest dip, from minus 5 to 5 hours. All eight dips fall "
       "on one curve, with a dip about 1.6 percent deep and 3 hours wide, a rounded floor and sloping sides.")


@figure("a1-13-opening", size=(FULL, 3.4), aspect="auto", alt=ALT)
def opening(c):
    top = ph.Frame(c, (0.0, 28.5), YR, box=(0, 3.3, 10.0, 5.8))
    top.axes("t", "F", r"d", "", xticks=[0, 4, 8, 12, 16, 20, 24, 28], yticks=YT, yticklabels=YL, grid=False)
    for x, y in zip(TM - T_START, FM):
        top.point(x, y, color="ink", r=0.7)
    bot = ph.Frame(c, (-5.0, 5.0), YR, box=(2.0, 0, 8.0, 2.4))
    bot.axes(r"t - t_\mathrm{mid}", "F", r"h", "", xticks=[-4, -2, 0, 2, 4], yticks=YT, yticklabels=YL,
             grid=False)
    for x, y in zip(HOURS[SEL], FM[SEL]):
        bot.point(x, y, color="ink", r=0.9)
    c.text(top(28.5, 1.0022), "every 3.52 days", pos="left", size="footnotesize")
    c.text(bot(1.8, 0.9865), "eight dips, folded", pos="right", size="footnotesize")
