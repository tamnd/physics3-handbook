"""A1, Chapter 1, fig:sky-eqtime. The equation of time over 2027, apparent minus mean solar time, with its two parts.

The thick line is eqtime_min of sims/A1/skychart/out/year.csv (one value a day). The thin lines are its two parts,
computed here with the low-accuracy formulas of the Sun of Meeus, chapter 25, at 12:00 UT each day: the part of the
ellipse is the mean longitude minus the true longitude, -C (C the equation of the centre), and the part of the tilt
is the true longitude minus the right ascension, lambda - alpha (the reduction to the equator); 1 degree is 4 min.
Their sum, L0 - alpha, agrees with skychart to 0.01 min. The text gives their swings, 7.7 and 9.9 min.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

MONTH_DAY = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334, 365]
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

YEAR = k.year()
DAY = np.array([r["day"] - 1 for r in YEAR])          # 0 on 1 January
EQ = np.array([r["eqtime_min"] for r in YEAR])


def parts(t):
    """The two parts of the equation of time in minutes at the Julian date t: (ellipse, tilt)."""
    c = (t - k.J2000) / 36525
    L0 = 280.46646 + 36000.76983 * c + 0.0003032 * c * c
    M = math.radians(357.52911 + 35999.05029 * c - 0.0001537 * c * c)
    C = ((1.914602 - 0.004817 * c - 0.000014 * c * c) * math.sin(M) + (0.019993 - 0.000101 * c) * math.sin(2 * M)
         + 0.000289 * math.sin(3 * M))
    lam = L0 + C
    eps = math.radians(23.439291 - 0.0130042 * c)
    alpha = math.degrees(math.atan2(math.cos(eps) * math.sin(math.radians(lam)), math.cos(math.radians(lam))))
    return -4 * C, 4 * ((lam - alpha + 180) % 360 - 180)


T0 = k.jd(2027, 1, 1, 12, 0, tz=0)
PARTS = np.array([parts(T0 + d) for d in DAY])
ELL, TILT = PARTS[:, 0], PARTS[:, 1]

# the numbers of the caption and the text
i0, i1 = int(np.argmin(EQ)), int(np.argmax(EQ))
assert YEAR[i0]["date"] == "2027-02-11" and round(EQ[i0], 1) == -14.2
assert YEAR[i1]["date"] == "2027-11-03" and round(EQ[i1], 1) == 16.4
ZEROS = [DAY[i] + EQ[i] / (EQ[i] - EQ[i + 1]) for i in range(len(EQ) - 1) if EQ[i] * EQ[i + 1] < 0]
# near 15 April, 13 June, 1 September and 25 December (days 104, 163, 243, 358 from 1 January)
assert len(ZEROS) == 4 and all(abs(z - d) < 1.0 for z, d in zip(ZEROS, (104.5, 162.5, 243.5, 358.5)))
assert round(ELL.max(), 1) == 7.7 and round(-ELL.min(), 1) == 7.7
assert round(TILT.max(), 1) == 9.9 and round(-TILT.min(), 1) == 9.9
assert np.max(np.abs(ELL + TILT - EQ)) < 0.02

X0, X1, Y0, Y1 = 0, 365, -17, 19

ALT = ("A graph of the equation of time, apparent minus mean solar time in minutes, over the twelve months of 2027. "
       "A thick curve starts near -3 minutes in January, falls to its least, -14.2 minutes on 11 February, rises "
       "through zero near 15 April to a small peak of about 4 minutes in mid May, falls through zero near 13 June "
       "to about -6 minutes in late July, rises through zero near 1 September to its largest, 16.4 minutes on 3 "
       "November, and falls through zero near 25 December. Two thin curves are its parts: the part of the ellipse "
       "of the orbit, a wave of one cycle a year between about -7.7 and +7.7 minutes, and the part of the tilt of "
       "the axis, a wave of two cycles a year between about -9.9 and +9.9 minutes.")


@figure("a1-01-eqtime", size=(FULL, 2.7), aspect="auto", alt=ALT)
def eqtime(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    f.axes("", "E_t", "", "min", xticks=MONTH_DAY, xticklabels=[""] * 13, yticks=[-15, -10, -5, 0, 5, 10, 15],
           over=(0.04 * (X1 - X0), 0.05 * (Y1 - Y0)))
    for m, name in enumerate(NAMES):
        c.text(f((MONTH_DAY[m] + MONTH_DAY[m + 1]) / 2, Y0), name, pos="below", gap=3, color="mutedtext")
    c.segment(f(X0, 0), f(X1, 0), color="muted", width=0.5)
    c.path(f.pts(DAY, ELL), color="ink", width=0.6, dash="dashed")
    c.path(f.pts(DAY, TILT), color="ink", width=0.6, dash="dotted")
    c.curve(f.pts(DAY, EQ), color="accent", width=1.6)
    j = int(np.argmin(ELL))
    c.text(f(DAY[j], ELL[j]), "ellipse", pos="below", gap=3)
    j = int(np.argmin(TILT[150:300])) + 150
    c.text(f(DAY[j], TILT[j]), "tilt", pos="below", gap=3)
    for z in ZEROS:
        c.point(f(z, 0), r=1.8, color="accent")
    c.point(f(DAY[i0], EQ[i0]), r=2.2, color="accent")
    c.text(f(DAY[i0], EQ[i0]), r"$-14.2$ min, 11 Feb", pos="below right", gap=3)
    c.point(f(DAY[i1], EQ[i1]), r=2.2, color="accent")
    c.text(f(DAY[i1], EQ[i1]), r"16.4 min, 3 Nov", pos="above left", gap=2)
