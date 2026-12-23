"""A1, Chapter 10, fig:mwy-lab-kepler. Kepler's third law for three central masses: the period P against the
semi-major axis a, on logarithmic scales, as in fig:kep-third-law of chapter 3. Each line is P^2 = a^3 / M with a in
au, P in years and M in solar masses, a line of slope 3/2; a larger mass moves the line down.

The planets (M = 1): the mean elements of J2000 in the helper _a1_03 (Standish and Williams, JPL), periods in days of
365.25. The four Galilean moons round Jupiter: the mean semi-major axes and sidereal periods of the JPL planetary
satellite mean elements (Io 421 700 km and 1.769 d, Europa 671 034 km and 3.551 d, Ganymede 1 070 412 km and
7.155 d, Callisto 1 882 709 km and 16.689 d); their line is M = 9.546e-4, the mass of Jupiter. The S-stars round
Sgr A*: the ten stars of fig:mwy-s-stars, a (arcsec) and P from Table 3 of gillessen2017 (data/A1/gravity-s2), with
a in au = a (arcsec) x 8300 for the distance 8.3 kpc; their line is the mass of S2, a^3 / P^2 = 4.4 million solar
masses. S2 is in the accent.

The program checks that the planets lie on M = 1 to 0.2 %, that the moons give the mass of Jupiter to 1 %, that S2
gives 4.4 million solar masses to two digits, and that the ten S-stars agree with it to 2 %.
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_10c import D_AU, M_S2, stars

YR = 365.25
KM_AU = 1.495978707e8
PLANETS = {n: (p3.A[n], p3.P[n] / YR) for n in p3.A}
MOONS = {"Io": (421700 / KM_AU, 1.769138 / YR), "Europa": (671034 / KM_AU, 3.551181 / YR),
         "Ganymede": (1070412 / KM_AU, 7.154553 / YR), "Callisto": (1882709 / KM_AU, 16.689018 / YR)}
M_JUP = 9.546e-4
S = stars()
NAMES = ["S4", "S9", "S12", "S13", "S14", "S18", "S21", "S38", "S55", "S2"]
SSTARS = {n: (S[n]["a_arcsec"] * D_AU, S[n]["P_yr"]) for n in NAMES}


def mass(a: float, p: float) -> float:
    return a ** 3 / p ** 2


assert len(PLANETS) == 8 and all(abs(mass(a, p) - 1) < 0.002 for a, p in PLANETS.values())
assert all(abs(mass(a, p) / M_JUP - 1) < 0.01 for a, p in MOONS.values())
assert abs(MOONS["Io"][0] - 0.002819) < 1e-6
M_STAR = mass(*SSTARS["S2"])
assert round(M_STAR / 1e5) == 44 and round(M_S2 / 1e5) == 44           # 4.4 million, from the table and the chapter
assert all(abs(mass(a, p) / M_STAR - 1) < 0.02 for a, p in SSTARS.values())
assert 1000 < SSTARS["S2"][0] < 1050 and abs(SSTARS["S2"][1] - 16.0) < 0.01
# the lines in the frame: log P = 1.5 log a - 0.5 log M
LOGM = {"sun": 0.0, "jup": math.log10(M_JUP), "sgr": math.log10(4.4e6)}

ALT = ("A graph on logarithmic scales of the period, from 0.001 to 1000 years, against the semi-major axis, from "
       "0.001 to 10 000 au. Three parallel straight lines of slope 3/2 cross it. The upper left line, for Jupiter of "
       "about one thousandth of a solar mass, carries its four large moons, at a few thousandths of an au and "
       "periods of days. The middle line, for the Sun, carries the eight planets. The lowest line, for 4.4 million "
       "solar masses, carries ten S-stars round Sgr A*, at about 900 to 3000 au and periods of 13 to 80 years; "
       "S2, in red, is at 1040 au and 16 years.")


@figure("a1-10-lab-kepler", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def lab_kepler(c):
    f = ph.Frame(c, (-3, 4), (-3, 3))
    xt = list(range(-3, 5))
    yt = list(range(-3, 4))
    pw = lambda k: "1" if k == 0 else ("10" if k == 1 else f"10^{{{k}}}")
    f.axes("a", "P", r"\mathrm{au}", r"\mathrm{yr}", xticks=xt, yticks=yt, xticklabels=[pw(k) for k in xt],
           yticklabels=[pw(k) for k in yt], over=(0.12, 0.1))
    for key, lm in LOGM.items():
        # the line from the bottom of the frame to its top or right side
        x0 = max(-3.0, (-3 + 0.5 * lm) / 1.5)
        x1 = min(4.0, (3 + 0.5 * lm) / 1.5)
        xs = np.array([x0, x1])
        c.path(f.pts(xs, 1.5 * xs - 0.5 * lm), color="accent" if key == "sgr" else "muted", width=style.CTRL,
               dash="dashed")
    for group in (PLANETS, MOONS, SSTARS):
        for n, (a, p) in group.items():
            pt = f(math.log10(a), math.log10(p))
            if n == "S2":
                continue
            c.point(pt, r=1.6, color="ink", hollow=group is MOONS)
    s2 = f(math.log10(SSTARS["S2"][0]), math.log10(SSTARS["S2"][1]))
    c.point(s2, r=2.0, color="accent")
    c.text(s2, "S2", pos="above left", gap=2.5, color="accent")
    c.text(f(0.05, 1.75), "Jupiter, $9.5 \\times 10^{-4}\\,M_\\odot$", pos="above left", gap=0)
    c.text(f(-0.6, -1.0), "Sun, $1\\,M_\\odot$", pos="below right", gap=0)
    c.text(f(1.75, -0.85), "Sgr A*, $4.4 \\times 10^{6}\\,M_\\odot$", pos="below right", gap=0, color="accent")
