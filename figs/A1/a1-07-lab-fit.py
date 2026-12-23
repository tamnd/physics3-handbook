"""A1, Chapter 7, fig:str-lab-fit. The sample record of the lab: the longitude psi of the spot 13664 from the central
meridian against the time t from 4 May 2024 at 00:00 UT, read from the five HMI images (data/A1/sdo-hmi/extract/
spots.csv, x_R and y_R) by the simple formulas phi = asin Y and psi = asin(X / cos phi), with the tilt of the axis
taken as zero. The line is the least-squares fit (linear_fit, unweighted). Its slope is the rate omega in degrees a
day, and 360 degrees / omega is the synodic period.

The program checks the numbers of the text: omega = 12.61 +- 0.09 degrees a day, T_syn = 28.55 +- 0.20 d, T_sid = 26.48
d with 1/T_sid = 1/T_syn + 1/T_yr, every point within 0.6 degree of the line, the latitude near -18 degrees.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib.physics import Frame, linear_fit

from _a1_07 import YEAR_DAYS, lab_spots

S = lab_spots()
T = np.array([s["t"] for s in S])
PSI = np.array([s["lon"] for s in S])
FIT = linear_fit(T, PSI)
T_SYN = 360 / FIT.slope
DT_SYN = T_SYN * FIT.slope_err / FIT.slope
T_SID = 1 / (1 / T_SYN + 1 / YEAR_DAYS)
assert abs(FIT.slope - 12.61) < 0.005 and abs(FIT.slope_err - 0.09) < 0.005, FIT
assert abs(T_SYN - 28.55) < 0.005 and abs(DT_SYN - 0.20) < 0.005
assert abs(T_SID - 26.48) < 0.005
assert np.abs(PSI - FIT(T)).max() < 0.6
assert all(-18.5 < s["lat"] < -17.0 for s in S)

ALT = ("A graph of the longitude of the spot, in degrees from the central meridian, against the time in days from 4 "
       "May. Five points climb from minus 40 degrees at day 0 to plus 60 degrees at day 8, and a straight line runs "
       "through all of them. Its slope is 12.6 degrees a day.")


@figure("a1-07-lab-fit", size=(WIDE, 2.1), alt=ALT, aspect="auto")
def lab_fit(c):
    f = Frame(c, (0, 9), (-60, 80), box=(0, 0, 3.5, 1.7))
    f.axes("t", "\\psi", "d", "°", xticks=range(0, 10), yticks=(-60, -40, -20, 0, 20, 40, 60, 80))
    f.curve(lambda t: float(FIT(t)), 0, 9, n=2, label=None)
    for t, p in zip(T, PSI):
        f.point(t, p, r=2.2)
    c.label(f(2.0, 40), f"\\omega = {FIT.slope:.2f} \\pm {FIT.slope_err:.2f}\\ \\mathrm{{°/d}}", pos="center",
            color="accent")
