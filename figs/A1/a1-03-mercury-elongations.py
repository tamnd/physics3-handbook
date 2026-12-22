"""A1, Chapter 3, fig:kep-mercury-elongations. The 164 greatest elongations of Mercury from 2010 to 2035, against the
date: east (evening) filled, west (morning) hollow. They spread from 17.9 to 27.8 degrees, because the orbit of
Mercury is far from a circle: the planet is 0.307 au from the Sun at perihelion and 0.467 au at aphelion, and
sin(eps_max) = a gives the two dashed lines, arcsin 0.307 = 17.9 degrees and arcsin 0.467 = 27.8 degrees. The mean of
sin(eps_max) over all 164 is 0.381, close to the mean radius 0.387 au.

The data: events-2010-2035.csv of data/A1/horizons-sky (JPL Horizons, DE441).
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def year(t):
    return 2000.0 + (np.asarray(t) - 2451544.5) / 365.25


EAST = [(e["jd_ut"], e["elong_deg"]) for e in p3.events("Mercury", "greatest east elongation")]
WEST = [(e["jd_ut"], e["elong_deg"]) for e in p3.events("Mercury", "greatest west elongation")]
ALL = np.array([g for _, g in EAST + WEST])
A, Q = p3.A["Mercury"] * (1 - p3.E["Mercury"]), p3.A["Mercury"] * (1 + p3.E["Mercury"])
LO, HI = math.degrees(math.asin(A)), math.degrees(math.asin(Q))
# the numbers of the text
assert len(ALL) == 164 and abs(ALL.min() - 17.86) < 0.01 and abs(ALL.max() - 27.83) < 0.01
assert abs(np.sin(np.radians(ALL)).mean() - 0.381) < 0.0005
assert abs(A - 0.3075) < 0.0001 and abs(Q - 0.4667) < 0.0001 and abs(LO - 17.91) < 0.01 and abs(HI - 27.82) < 0.01

ALT = ("A graph of the greatest elongations of Mercury, in degrees, against the year, from 2010 to 2035. There are 164 "
       "points, filled for the eastern elongations and hollow for the western ones. They lie between two dashed "
       "lines, at 17.9 degrees, marked perihelion, and at 27.8 degrees, marked aphelion, and they fill the band "
       "between them in a pattern that repeats every few years.")


@figure("a1-03-mercury-elongations", size=(FULL, 2.0), aspect="auto", alt=ALT)
def mercury_elongations(c):
    f = ph.Frame(c, (2010, 2036), (15, 31))
    f.axes("", r"\varepsilon_\mathrm{max}", "", r"^\circ", xticks=[2010, 2015, 2020, 2025, 2030, 2035],
           yticks=[15, 20, 25, 30])
    for y, words, pos in ((LO, "perihelion, 0.307 au", "below left"), (HI, "aphelion, 0.467 au", "above left")):
        c.path([f(2010, y), f(2036, y)], color="accent", width=0.6, dash="dashed")
        c.text(f(2036, y), words, pos=pos, gap=2, color="accent")
    for evs, hollow in ((EAST, False), (WEST, True)):
        for t, g in evs:
            c.point(f(float(year(t)), g), r=1.3, hollow=hollow)
