"""M1, Chapter 13, fig:equivalence-tests. Tests of the equivalence principle from Newton to MICROSCOPE: the bound on
the size of the Eotvos parameter eta at the 95 percent level against the year (data/M1/equivalence-tests). For a
measured value the bound is |eta| + 2 sigma; for a test that gives only a bound, the bound. The scale is logarithmic."""

import csv
import math
import os

from phb.figlib import FULL, figure

from _m1_13 import DATA, Frame

ALT = ("A graph of the bound on eta, the relative difference of the free-fall accelerations of two bodies, against "
       "the year, on a logarithmic scale from one in a hundred to one in ten to the sixteenth. The points fall from "
       "about ten to the minus 3 for the pendulums of Newton in 1687, through a few parts in a billion for Eotvos "
       "in 1922, to about ten to the minus 13 for torsion balances and lunar laser ranging, and to 7 times ten to "
       "the minus 15 for the satellite MICROSCOPE in 2022.")

NAMES = {"newton1687": "Newton", "eotvos1922": "E\\\"otv\\\"os", "roll1964": "Roll, Krotkov, Dicke",
         "braginsky1972": "Braginsky, Panov", "schlamminger2008": "E\\\"ot-Wash",
         "williams2012": "lunar laser ranging", "touboul2017": "MICROSCOPE 2017", "touboul2022": "MICROSCOPE 2022"}
SIDE = {"newton1687": "right", "eotvos1922": "right", "roll1964": "left", "braginsky1972": "left",
        "schlamminger2008": "above", "williams2012": "below left", "touboul2017": "right", "touboul2022": "below"}


def rows():
    path = os.path.join(DATA, "equivalence-tests", "extract", "tests.csv")
    out = []
    with open(path) as f:
        for r in csv.DictReader(f):
            if r["bound"]:
                b = float(r["bound"])
            else:
                b = abs(float(r["eta"])) + 2 * float(r["sigma"])
            out.append((int(r["year"]), r["key"], b))
    return out


@figure("m1-13-equivalence-tests", size=(FULL, 3.3), alt=ALT)
def tests(c):
    data = rows()
    assert len(data) == 8 and abs(data[-1][2] - 6.9e-15) < 0.1e-15
    f = Frame(c, (1650, 2050), (-16, -2), (0.0, 0.0, 9.0, 5.2))
    f.axes(xlabel="\\text{year}", ylabel="\\text{bound on }|\\eta|", xticks=[1700, 1800, 1900, 2000],
           yticks=[-16, -14, -12, -10, -8, -6, -4, -2], xat=-16,
           yticklabels=[f"10^{{{k}}}" for k in (-16, -14, -12, -10, -8, -6, -4, -2)])
    for year, key, b in data:
        p = f(year, math.log10(b))
        c.point(p, color="accent", r=2.2)
        c.label(p, NAMES[key], pos=SIDE[key], math=False, gap=4)
