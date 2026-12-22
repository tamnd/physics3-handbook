"""A1, Chapter 2, fig:ems-moonrise. The time of moonrise in Hanoi (21.0285 N, 105.8542 E, UTC+7) for each day of
January 2027, against the line of the mean delay of 50.5 min a day (dashed).

The times come from the Moon of sims/A1/skychart (model.MoonPlace, topocentric): the moment, found minute by minute
and refined, when the upper limb of the Moon rises, its centre at -(34' + the semidiameter) for the refraction. They
are copied below to the second. The mean delay is 1440 min (1/(1 - 1/T_syn) - 1) with T_syn = 29.530589 d, 50.5 min;
the dashed line has that slope and passes through the middle of the points. The program checks the caption: the
delay runs from 32 min on 13 January to 71 min on 22 January, and 29 January has no moonrise (23:34 on 28 January,
00:29 on 30 January).
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

# day of January, clock time of the rise (UTC+7); the rise of 30 January is at 00:29:42
RISES = """1 00:47:49  2 01:41:45  3 02:36:06  4 03:30:48  5 04:25:02  6 05:17:36  7 06:07:09  8 06:52:44
9 07:34:07  10 08:11:39  11 08:46:08  12 09:18:37  13 09:50:19  14 10:22:31  15 10:56:40  16 11:34:24
17 12:17:29  18 13:07:35  19 14:05:42  20 15:11:09  21 16:21:04  22 17:31:35  23 18:39:36  24 19:43:50
25 20:44:28  26 21:42:22  27 22:38:40  28 23:34:15  30 00:29:42  31 01:25:05"""
_w = RISES.split()
DAY = np.array([int(d) for d in _w[0::2]])
HOUR = np.array([int(t[:2]) + int(t[3:5]) / 60 + int(t[6:]) / 3600 for t in _w[1::2]])
T = (DAY - 1) * 24 + HOUR                       # hours from 1 January 0:00
DELAY = (np.diff(T) - 24) * 60                  # minutes, from each rise to the next
MEAN = 1440 * (1 / (1 - 1 / 29.530589) - 1)
assert round(MEAN, 1) == 50.5
assert 29 not in DAY and len(DAY) == 30
i, j = int(np.argmin(DELAY)), int(np.argmax(DELAY))
assert DAY[i + 1] == 13 and round(DELAY[i]) == 32 and DAY[j + 1] == 22 and round(DELAY[j]) == 71
assert RISES.startswith("1 00:47:") and "28 23:34:" in RISES and "30 00:29:" in RISES   # the clock times of the ALT and the caption, cut to the minute
SLOPE = MEAN / 60                               # hours a day
HOUR_UP = HOUR + 24 * (DAY > 29)                 # the rises of 30 and 31 January, counted on past midnight
Y0 = float(np.mean(HOUR_UP - SLOPE * (DAY - 1)))   # the clock time of the line on 1 January

ALT = ("A graph of the clock time of moonrise in Hanoi, from 0 to 24 hours, for each day of January 2027. The dots "
       "climb from 00:47 on 1 January to 23:34 on 28 January; 29 January has no moonrise, and the dots start again "
       "near midnight, at 00:29 on 30 January. A dashed straight line climbs 50.5 minutes a day, the mean delay. "
       "The dots climb slowly around 13 January, only 32 minutes a day, five days after the new Moon of 8 January, "
       "and fast around 22 January, 71 minutes a day, at the full Moon.")


@figure("a1-02-moonrise", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def moonrise(c):
    f = ph.Frame(c, (0, 32), (0, 24))
    f.axes("", "t", "", "h", xticks=(1, 5, 10, 15, 20, 25, 31), yticks=(0, 6, 12, 18, 24), over=(1.2, 1.6))
    c.text(f(16, 0), "day of January 2027", pos="below", gap=14, color="mutedtext")
    d_wrap = 1 + (24 - Y0) / SLOPE
    d_start = max(0.5, 1 - Y0 / SLOPE)               # the line starts at the axis, not below it
    c.path([f(d_start, Y0 + (d_start - 1) * SLOPE), f(d_wrap, 24)], color="ink", width=style.CTRL, dash="dashed")
    c.path([f(d_wrap, 0), f(31.5, (Y0 + 30.5 * SLOPE) - 24)], color="ink", width=style.CTRL, dash="dashed")
    for d, h in zip(DAY, HOUR):
        c.point(f(d, h), r=1.8, color="accent")
    for n, text in ((8, "new Moon"), (22, "full Moon")):
        c.path([f(n, 0), f(n, 24)], color="muted", width=style.CONSTR, dash="dotted", layer=0)
        c.text(f(n, 24), text, pos="above", gap=2, color="mutedtext")
    c.text(f(13, HOUR[DAY == 13][0]), "32 min a day", pos="above left", gap=4, halo=True)
    c.text(f(22, HOUR[DAY == 22][0]), "71 min a day", pos="below right", gap=5, halo=True)
    c.text(f(29, 7), "29 January: no moonrise", pos="left", gap=0, halo=True)
    c.path([f(29, 6.3), f(29, 0)], color="muted", width=style.CONSTR)
