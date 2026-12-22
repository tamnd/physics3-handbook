"""A1, Chapter 3, fig:kep-lab-results. Simulated readings of the lab lab:kep-jupiter-mass, not measurements.

The readings: the distance of Ganymede from the centre of Jupiter along the line of the moons, in diameters of
Jupiter, positive to the east, on the nine nights from 7 to 15 February 2027 at 15:00 UT (22:00 in Hanoi). They are
the values of JPL Horizons (the extract jupiter-moons-2027.csv of data/A1/horizons-sky, with the angular diameter of
Jupiter of the same day) plus a normal error of 0.3 diameter from the seed 20270211, rounded to 0.1.

The fit: s(t) = A sin(2 pi t / T + phi), with T found on a grid of 0.001 day and A and phi by least squares for each T.
The uncertainties of A and T come from the scatter s of the points about the curve, with three parameters fitted,
through the Jacobian of the model. The dashed curve is Horizons every 3 hours. The error bars, the scatter s = 0.15
diameter, are smaller than the dots.
"""

import csv
import datetime
import math
import os

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

PATH = os.path.join(p3.HS, "jupiter-moons-2027.csv")
ROWS = [r for r in csv.DictReader(line for line in open(PATH, encoding="utf-8") if not line.startswith("#"))]
FMT = "%Y-%b-%d %H:%M"
DIAM = {r["date_ut"][:11]: float(r["diam_arcsec"]) for r in ROWS if r["body"] == "Jupiter"}
T0 = datetime.datetime(2027, 2, 7, 0, 0)


def day(s):
    return (datetime.datetime.strptime(s, FMT) - T0).total_seconds() / 86400 + 7


GAN = sorted((day(r["date_ut"]), math.copysign(math.hypot(float(r["x_arcsec"]), float(r["y_arcsec"])),
                                                 float(r["x_arcsec"])) / DIAM[r["date_ut"][:11]])
             for r in ROWS if r["body"] == "Ganymede")
NIGHTS = [7 + i + 15 / 24 for i in range(9)]
TRUE = [v for t, v in GAN if any(abs(t - n) < 1e-6 for n in NIGHTS)]
READ = [-6.5, -1.7, 4.5, 7.6, 5.1, -1.2, -6.4, -6.8, -2.7]
assert len(TRUE) == 9
assert np.allclose(READ, np.round(np.array(TRUE) + np.random.default_rng(20270211).normal(0, 0.3, 9), 1))

t = np.array(NIGHTS) - (1 + 15 / 24)          # days from 1 February 15:00 UT, as in the text
y = np.array(READ)


def fit_at(T):
    w = 2 * math.pi / T
    m = np.vstack([np.sin(w * t), np.cos(w * t)]).T
    c = np.linalg.lstsq(m, y, rcond=None)[0]
    return float(((y - m @ c) ** 2).sum()), c


GRID = np.arange(5.0, 10.0, 0.001)
BEST = min(GRID, key=lambda T: fit_at(T)[0])
RSS, (CS, CC) = fit_at(BEST)
AMP, PHI = math.hypot(CS, CC), math.atan2(CC, CS)


def model(p, tt):
    return p[0] * np.sin(2 * math.pi * tt / p[1] + p[2])


P = np.array([AMP, BEST, PHI])
JAC = np.vstack([(model(P + 1e-6 * e, t) - model(P - 1e-6 * e, t)) / 2e-6 for e in np.eye(3)]).T
S2 = RSS / (len(y) - 3)
COV = S2 * np.linalg.inv(JAC.T @ JAC)
UA, UT = math.sqrt(COV[0, 0]), math.sqrt(COV[1, 1])
# the numbers of the text
assert round(BEST, 3) == 7.155 and round(UT, 3) == 0.030
assert round(AMP, 2) == 7.44 and round(UA, 2) == 0.07 and round(math.sqrt(S2), 2) == 0.15
DJ, G = 142984e3, 6.674e-11
A_M = AMP * DJ
M = 4 * math.pi ** 2 * A_M ** 3 / (G * (BEST * 86400) ** 2)
UM = M * math.hypot(3 * UA / AMP, 2 * UT / BEST)
assert round(A_M / 1e9, 3) == 1.063 and round(M / 1e27, 2) == 1.86 and round(UM / 1e27, 2) == 0.06
assert abs(M - 1.898e27) < UM          # within one uncertainty of the mass of Jupiter

ALT = ("A graph of simulated readings: the distance of Ganymede from Jupiter in diameters of Jupiter, east "
       "positive, against the date from 7 to 15 February 2027. Nine dots with small error bars swing from 6.5 "
       "west on 7 February to 7.6 east on 10 February and back to about 7 west on 14 February. A solid sine "
       "curve, the fit, passes through them, with a period of 7.155 days and an amplitude of 7.44 diameters. "
       "A dashed curve, the positions from JPL Horizons, lies on top of it.")


@figure("a1-03-lab-results", size=(FULL, 2.4), aspect="auto", alt=ALT)
def lab_results(c):
    f = ph.Frame(c, (6.6, 16.2), (-9.5, 9.5), box=(0, 0, 4.6, 1.9))
    f.axes("", "u", "", "", xticks=list(range(7, 16)), xticklabels=[f"{d}" for d in range(7, 16)],
           yticks=[-8, -4, 0, 4, 8], grid=False)
    c.text(f(11.4, -9.5), "February 2027 (UT)", pos="below", gap=14)
    c.path([f(6.6, 0), f(16.2, 0)], color="muted", width=0.4)
    xs = np.linspace(6.6, 16.2, 400)
    c.path([f(x, model(P, np.array([x - (1 + 15 / 24)]))[0]) for x in xs], color="accent", width=1.4)
    hz = [(d, v) for d, v in GAN if 6.6 <= d <= 16.2]
    c.path([f(d, v) for d, v in hz], color="ink", width=0.6, dash="dashed")
    for x, v in zip(NIGHTS, READ):
        c.path([f(x, v - math.sqrt(S2)), f(x, v + math.sqrt(S2))], color="ink", width=0.7)
        c.point(f(x, v), r=1.9)
    c.text(f(12.6, 8.0), "fit (solid), Horizons (dashed)", pos="right", gap=0)
