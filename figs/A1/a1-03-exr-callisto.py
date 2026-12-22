"""A1, Chapter 3, fig:kep-exr-callisto. Simulated readings of Callisto for the problem exr:kep-callisto, not
measurements: the distance of Callisto from the centre of Jupiter along the line of the moons, in diameters of
Jupiter, east positive, on the 15 nights from 3 to 17 February 2027 at 15:00 UT (22:00 in Hanoi). They are the values
of JPL Horizons (jupiter-moons-2027.csv of data/A1/horizons-sky) plus a normal error of 0.3 diameter from the seed
20270212, rounded to 0.1. The error bars, 0.3 diameter, are smaller than the dots.
"""

import csv
import math
import os

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

PATH = os.path.join(p3.HS, "jupiter-moons-2027.csv")
ROWS = [r for r in csv.DictReader(line for line in open(PATH, encoding="utf-8") if not line.startswith("#"))]
DIAM = {r["date_ut"][:11]: float(r["diam_arcsec"]) for r in ROWS if r["body"] == "Jupiter"}
CAL = {r["date_ut"]: math.copysign(math.hypot(float(r["x_arcsec"]), float(r["y_arcsec"])), float(r["x_arcsec"]))
       / DIAM[r["date_ut"][:11]] for r in ROWS if r["body"] == "Callisto"}
DAYS = list(range(3, 18))
TRUE = np.array([CAL[f"2027-Feb-{d:02d} 15:00"] for d in DAYS])
READ = [-13.0, -12.4, -11.1, -6.2, -1.5, 3.2, 7.6, 10.6, 13.3, 12.9, 11.3, 8.0, 3.9, -1.7, -5.9]
SIG = 0.3
assert np.allclose(READ, np.round(TRUE + np.random.default_rng(20270212).normal(0, SIG, len(DAYS)), 1))

ALT = ("A graph of simulated readings: the distance of Callisto from Jupiter in diameters of Jupiter, east "
       "positive, against the date from 3 to 17 February 2027. Fifteen dots with error bars of 0.3 diameter rise "
       "from 13.0 west on 3 February through zero between 7 and 8 February to 13.3 east on 11 February, and fall "
       "back through zero between 15 and 16 February to 5.9 west on 17 February.")


@figure("a1-03-exr-callisto", size=(FULL, 2.2), aspect="auto", alt=ALT)
def exr_callisto(c):
    f = ph.Frame(c, (2.3, 17.7), (-15, 15), box=(0, 0, 4.6, 1.7))
    f.axes("", "u", "", "", xticks=list(range(3, 18, 2)), xticklabels=[f"{d}" for d in range(3, 18, 2)],
           yticks=[-12, -6, 0, 6, 12], grid=True)
    c.text(f(10, -15), "February 2027 (UT)", pos="below", gap=14)
    c.path([f(2.3, 0), f(17.7, 0)], color="muted", width=0.5)
    for d, v in zip(DAYS, READ):
        x = d + 15 / 24
        c.path([f(x, v - SIG), f(x, v + SIG)], color="ink", width=0.7)
        c.point(f(x, v), r=1.8)
