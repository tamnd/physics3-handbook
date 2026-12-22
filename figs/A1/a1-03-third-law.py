"""A1, Chapter 3, fig:kep-third-law. The period against the semi-major axis, on logarithmic scales, for the eight
planets, the dwarf planets Ceres, Pluto and Eris, comet 1P/Halley and the far body 90377 Sedna. The line is
T/(1 yr) = (a/(1 au))^(3/2), eq:kep-third-years.

The planets: the mean elements of J2000 in the helper _a1_03 (Standish and Williams, JPL). The small bodies: the
osculating semi-major axis (au) and sidereal period (days) of the JPL Small-Body Database, read on 22 December 2026.
For the small bodies the database computes the period from a with the third law, so their points test the units only.
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

# name: (a in au, period in days) from the JPL Small-Body Database
SMALL = {"Ceres": (2.765552595, 1679.853), "Pluto": (39.58862939, 90981.716), "Eris": (67.93394688, 204516.66),
         "Halley": (17.92863505, 27728.046), "Sedna": (543.7195289, 4630851.18)}
YR = 365.25
PTS = {n: (p3.A[n], p3.P[n] / YR) for n in p3.A}
PTS.update({n: (a, t / YR) for n, (a, t) in SMALL.items()})
# the numbers of the text: a over a factor of 1400, T over a factor of 50 000, the law within 0.1 percent
amin, amax = min(a for a, _ in PTS.values()), max(a for a, _ in PTS.values())
tmin, tmax = min(t for _, t in PTS.values()), max(t for _, t in PTS.values())
assert 1350 < amax / amin < 1450 and 48000 < tmax / tmin < 53000
assert all(abs(t / a ** 1.5 - 1) < 0.002 for a, t in PTS.values())
assert abs(40 ** 1.5 - 253) < 0.5 and abs(39.59 ** 1.5 - 249.1) < 0.05

ALT = ("A graph on logarithmic scales of the period, from 0.1 to 20 000 years, against the semi-major axis, from 0.1 to "
       "1000 au. Thirteen points lie on one straight line of slope 3/2: from the lower left, Mercury, Venus, the "
       "Earth, Mars, Ceres, Jupiter, Saturn, comet Halley next to Uranus, Neptune, Pluto, Eris, and far out at the "
       "upper right Sedna, at 544 au and 12 700 years.")

LEFT = ("Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune")


@figure("a1-03-third-law", size=(FULL, 2.6), aspect="auto", alt=ALT)
def third_law(c):
    f = ph.Frame(c, (-1, 3), (-1, 4.5))
    xt = [-1, 0, 1, 2, 3]
    yt = [-1, 0, 1, 2, 3, 4]
    lab = {-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10^4"}
    f.axes("a", "T", r"\mathrm{au}", r"\mathrm{yr}", xticks=xt, yticks=yt, xticklabels=["0.1", "1", "10", "100", "1000"],
           yticklabels=[lab[y] for y in yt])
    c.path([f(-1, -1.5), f(3, 4.5)], color="accent", width=0.6, dash="dashed")
    for n, (a, t) in PTS.items():
        p = f(math.log10(a), math.log10(t))
        c.point(p, r=1.8, hollow=n not in LEFT)
        c.text(p, n, pos="above left" if n in LEFT and n != "Earth" else "below right", gap=2.5)
