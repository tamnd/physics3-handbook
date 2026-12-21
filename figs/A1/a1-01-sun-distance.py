"""A1, Chapter 1, fig:sky-sun-distance. The distance from the Earth to the Sun over 2027, in au, with the four
seasons of the northern half of the Earth.

skychart does not write the distance, so the program computes it with the formula of Meeus, chapter 25, the same
chapter as the place of the Sun in the helper: R = 1.000001018 (1 - e^2) / (1 + e cos nu), with e = 0.016708634 -
0.000042037 T and the true anomaly nu = M + C. The program checks the least distance, 0.983 au in early January, the
largest, 1.017 au in early July, and the swing of 3.4 percent of the least distance. The formula has no Moon: its
least distance falls on 4 January near 0 h UT, but the curve is so flat there (3e-6 au in a day) that the figure
gives no day, as the caption.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

MONTH_DAY = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def distance(t):
    """The distance from the Earth to the Sun in au at the Julian date t, Meeus 25.2 to 25.5."""
    c = (t - k.J2000) / 36525
    e = 0.016708634 - 0.000042037 * c - 0.0000001267 * c * c
    m = 357.52911 + 35999.05029 * c - 0.0001537 * c * c
    C = ((1.914602 - 0.004817 * c - 0.000014 * c * c) * math.sin(math.radians(m))
         + (0.019993 - 0.000101 * c) * math.sin(math.radians(2 * m)) + 0.000289 * math.sin(math.radians(3 * m)))
    return 1.000001018 * (1 - e * e) / (1 + e * math.cos(math.radians(m + C)))


T0 = k.jd(2027, 1, 1, 0, 0, tz=0)                      # 0 h UT on 1 January 2027
DAY = np.arange(0, 365.001, 0.25)
R = np.array([distance(T0 + d) for d in DAY])
i0, i1 = int(np.argmin(R)), int(np.argmax(R))
assert DAY[i0] < 7 and round(R[i0], 3) == 0.983              # early January (4 January, 0 h UT)
assert 181 <= DAY[i1] < 188 and round(R[i1], 3) == 1.017      # early July (5 July, 18 h UT)
assert round(100 * (R[i1] - R[i0]) / R[i0], 1) == 3.4
# halving the step of the days keeps these digits
R2 = np.array([distance(T0 + d) for d in np.arange(0, 365.001, 0.125)])
assert round(R2.min(), 3) == 0.983 and round(R2.max(), 3) == 1.017
assert round(100 * (R2.max() / R2.min() - 1), 1) == 3.4
# the equinoxes and the solstices of 2027 (the days of year.csv), the starts of the northern seasons
SEASON_DAY = [78, 171, 265, 355]
SEASONS = [("winter", 39), ("spring", 124.5), ("summer", 218), ("autumn", 310)]

X0, X1, Y0, Y1 = 0, 365, 0.976, 1.024

ALT = ("A graph of the distance from the Earth to the Sun over the twelve months of 2027, in astronomical units, "
       "from 0.976 to 1.024 up the side. The curve is a smooth wave, least, 0.983, in early January and largest, "
       "1.017, in early July. Dashed vertical lines at the equinoxes and the solstices, 20 March, 21 June, "
       "23 September and 22 December, split the year into the northern seasons, named along the top: winter, spring, "
       "summer and autumn. The Earth is nearest the Sun in the northern winter. The swing is 3.4 percent.")


@figure("a1-01-sun-distance", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def sun_distance(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    yt = [0.98, 0.99, 1.00, 1.01, 1.02]
    f.axes("", "r", "", "au", xticks=MONTH_DAY, xticklabels=[""] * 13, yticks=yt,
           yticklabels=[f"{t:.2f}" for t in yt], over=(14, 0.002))
    for m, name in enumerate(NAMES):
        c.text(f((MONTH_DAY[m] + MONTH_DAY[m + 1]) / 2, Y0), name, pos="below", gap=3, color="mutedtext")
    for d in SEASON_DAY:
        c.segment(f(d, Y0), f(d, Y1), color="muted", width=0.6, dash="dashed")
    for name, d in SEASONS:
        c.text(f(d, 1.0215), name, pos="center", color="mutedtext")
    c.path(f.pts(DAY, R), color="accent", width=1.5)
    c.point(f(DAY[i0], R[i0]), r=2.2, color="accent")
    c.point(f(DAY[i1], R[i1]), r=2.2, color="accent")
    c.text(f(DAY[i0], R[i0]), "0.983 au", pos="below right", gap=3)
    c.text(f(DAY[i1] + 14, 1.0106), "1.017 au", pos="center")
