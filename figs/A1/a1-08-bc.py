"""A1, Chapter 8, fig:hrd-bc. The bolometric correction BC_V = M_bol - M_V against the effective temperature, on a
log scale with the temperature growing to the left. Filled dots joined by a line: the mean dwarfs of Pecaut and
Mamajek (2013), O3 V to M8 V. Hollow circles: red supergiants from the MARCS models of Levesque et al. (2005),
table 6, at 3500, 3600, 3700, 3800 and 4000 K. The named points: the Sun (BC_V = 4.74 - 4.81 = -0.07, mamajek2015
and ex:dst-sun-absolute), Betelgeuse (M2 I, 3650 K and BC_V = -1.57, levesque2005, tables 4 and 5) and Rigel
(12 000 K, BC = -0.78, przybilla2006, table 3).

The program checks that BC_V of the dwarfs is largest, near 0, between 7000 and 8500 K, and falls below -3 at both
ends of the sequence (above 32 000 K and below 3100 K).
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (math.log10(50000), math.log10(2400)), (-6.0, 0.6)
BOX = (0.0, 0.0, 4.0, 2.6)
TT = (40000, 20000, 10000, 5000, 3000)
D = t.dwarfs()
LEVESQUE = [(3500, -2.18), (3600, -1.75), (3700, -1.45), (3800, -1.23), (4000, -0.92)]
NAMED = [("Sun", t.T_SUN, t.BC_SUN, "below"), ("Betelgeuse", t.BETELGEUSE["teff"], t.BETELGEUSE["bc"], "left"),
         ("Rigel", t.RIGEL["teff"], t.RIGEL["bc"], "below left")]

top = max(D, key=lambda d: d["bcv"])
assert 7000 < top["teff"] < 8500 and abs(top["bcv"]) < 0.05
assert all(d["bcv"] < -3 for d in D if d["teff"] > 32000 or d["teff"] < 3100)
assert round(t.BC_SUN, 2) == -0.07

ALT = ("A graph of the bolometric correction, from minus 6 at the bottom to 0.6 at the top, against temperature on a "
       "log scale from 50 000 kelvin at the left to 2400 kelvin at the right. A chain of blue dots for "
       "main-sequence stars forms an arch: from minus 4 at 45 000 kelvin it rises to a top near 0 between 7000 and "
       "8000 kelvin and falls again to minus 5.6 at 2570 kelvin. The Sun sits near the top at minus 0.07. Five "
       "hollow circles for red supergiant models run from minus 0.9 at 4000 kelvin to minus 2.2 at 3500 kelvin, a "
       "little below the dwarfs, and Betelgeuse sits among them at minus 1.6. Rigel sits at minus 0.8 at 12 000 "
       "kelvin, close to the dwarfs.")


@figure("a1-08-bc", size=(4.25, 2.9), aspect="auto", alt=ALT)
def bc(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"T", r"BC_V", r"\mathrm{K}", "", xticks=[math.log10(x) for x in TT],
           xticklabels=[r"40\,000", r"20\,000", r"10\,000", "5000", "3000"], yticks=[-6, -5, -4, -3, -2, -1, 0],
           xat=YR[0], over=(0.2, 0.15))
    pts = [f(math.log10(d["teff"]), d["bcv"]) for d in D]
    c.path(pts, color="series1", width=style.VECTOR)
    for p in pts:
        c.point(p, color="series1", r=1.3)
    for temp, b in LEVESQUE:
        c.point(f(math.log10(temp), b), color="series2", r=1.8, hollow=True)
    for name, temp, b, pos in NAMED:
        p = f(math.log10(temp), b)
        c.point(p, color="ink", r=1.8)
        c.text(p, name, pos=pos, gap=3, size="footnotesize", halo=True)
    c.text(f(math.log10(20000), -1.3), "main sequence", pos="above right", gap=2, size="footnotesize",
           color="series1", halo=True)
    c.text(f(math.log10(3500), -2.18), "red supergiants", pos="below", gap=4, size="footnotesize", color="series2",
           halo=True)
