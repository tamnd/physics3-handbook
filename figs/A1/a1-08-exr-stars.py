"""A1, Chapter 8, exercises. An HR diagram with five stars marked by letters, for the reader to name the group of
each and to find its radius from L = 4 pi R^2 sigma T^4. The frame is that of fig:hrd-radius-lines without the lines
of constant radius; the line is the main sequence of the mean dwarfs of Pecaut and Mamajek (2013).

The stars (temperature in K, luminosity in L_sun) are made up for the exercise: A (20 000, 0.001), B (4000, 300),
C (3500, 200 000), D (6000, 1.2), E (3200, 0.005). The program checks the radii of the solution: A 0.0026, B 36,
C 1200, D 1.0 and E 0.23 solar radii, and that D and E lie within a factor of 2 in luminosity of the main sequence.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (math.log10(50000), math.log10(2200)), (-4.5, 6.2)
BOX = (0.0, 0.0, 3.9, 3.3)
TT = (40000, 20000, 10000, 5000, 3000)
STARS = {"A": (20000, 0.001), "B": (4000, 300.0), "C": (3500, 2.0e5), "D": (6000, 1.2), "E": (3200, 0.005)}
R = {k: t.radius(lum, temp) for k, (temp, lum) in STARS.items()}
for k, want in (("A", 0.0026), ("B", 36), ("C", 1200), ("D", 1.0), ("E", 0.23)):
    assert abs(R[k] / want - 1) < 0.03, (k, R[k])
MS = [(math.log10(d["teff"]), d["logl"]) for d in t.dwarfs()]


def ms_at(x: float) -> float:
    for (x0, y0), (x1, y1) in zip(MS, MS[1:]):
        if x1 <= x <= x0:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    raise ValueError(x)


for k in "DE":
    temp, lum = STARS[k]
    assert abs(math.log10(lum) - ms_at(math.log10(temp))) < math.log10(2), k

ALT = ("A graph of luminosity in solar units, on a log scale from 0.0001 to a million, against temperature on a log "
       "scale from 50 000 kelvin at the left to 2200 kelvin at the right, with the main sequence as a line from upper "
       "left to lower right. Five dots carry letters. A sits low at 20 000 kelvin and 0.001 solar luminosity, far "
       "below the line. B sits at 4000 kelvin and 300 solar luminosities, above the line. C sits at the top right, "
       "3500 kelvin and 200 000 solar luminosities. D sits on the line at 6000 kelvin and 1.2 solar luminosities, "
       "and E on the line at 3200 kelvin and 0.005 solar luminosity.")


@figure("a1-08-exr-stars", size=(4.25, 3.6), aspect="auto", alt=ALT)
def exr_stars(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"T", r"L/L_\odot", r"\mathrm{K}", "", xticks=[math.log10(x) for x in TT],
           xticklabels=[r"40\,000", r"20\,000", r"10\,000", "5000", "3000"], yticks=[-4, -2, 0, 2, 4, 6],
           yticklabels=[r"10^{-4}", r"10^{-2}", "1", r"10^{2}", r"10^{4}", r"10^{6}"], over=(0.2, 0.15))
    c.path([f(*p) for p in MS], color="series1", width=style.VECTOR)
    c.text(f(math.log10(12500), 1.75), "main sequence", pos="left", gap=3, size="footnotesize", halo=True)
    for k, (temp, lum) in STARS.items():
        p = f(math.log10(temp), math.log10(lum))
        c.point(p, color="ink", r=1.9)
        c.text(p, k, pos="above right", gap=2, halo=True)
