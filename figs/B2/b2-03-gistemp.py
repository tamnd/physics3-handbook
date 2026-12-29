"""B2, Chapter 3, fig:ghg-gistemp, Section 5 (the warming measured). The yearly means of GISTEMP v4, 1880 to 2025,
counted from their mean of 1880 to 1900 (data/B2/gistemp, refs/gistemp2026), with the 95 percent uncertainty of
each year up to 2020 drawn as a band of that half width on each side (refs/lenssen2024). The lines are the one-box
model of eq:ghg-response with a mixed layer of 70 m, c_a = 2.93e8 J/(m^2 K), stepped each month from rest in 1750 and
driven by the total effective radiative forcing of each year since 1750 (data/B2/ar6-erf, refs/smith2021), counted
from the mean of 1880 to 1900 of the model: dashed with lambda_c = 1.16 W/(m^2 K) (1.69 K for 2010 to 2019), solid
with lambda_c + kappa_o = 2.00 W/(m^2 K) (eq:ghg-deep-ocean, 1.08 K). The forcing data end in 2019."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03b import BOX_DEEP, BOX_LAM, CI95, GISTEMP  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

YS = sorted(GISTEMP)
CY = sorted(CI95)
assert YS[0] == 1880 and YS[-1] == 2025 and CY[-1] == 2020
assert min(GISTEMP.values()) > -0.6 and max(BOX_LAM.values()) < 2.0 and min(BOX_DEEP.values()) > -0.6
PINA = min(range(1990, 1996), key=lambda y: BOX_DEEP[y] - BOX_DEEP[1990])
assert PINA in (1992, 1993) and BOX_DEEP[PINA] < BOX_DEEP[1990]

ALT = ("A graph of the temperature of the globe in kelvin above the mean of 1880 to 1900, from -0.6 to 2, against "
       "the year, from 1880 to 2025. A jagged line of the yearly means, in a grey band that is wide at first and "
       "narrow later, stays near 0 to about 1910, rises a little to 1940, levels off to about 1975, and then climbs "
       "to about 1.5 in 2024. A dashed model line rises steadily and ends near 1.9 in 2019, well above the data "
       "after 2000. A solid model line follows the data closely and ends near 1.2. Both model lines dip just after 1991 "
       "after the eruption of Pinatubo, and in a few earlier years after other eruptions.")


@figure("b2-03-gistemp", size=(5.3, 3.0), aspect="auto", alt=ALT)
def gistemp(c):
    ph.plot_frame(c, 1880, 2026, -0.6, 2.0, x="t", y=r"\Delta T", yunit="K",
                  xticks=[1880, 1900, 1920, 1940, 1960, 1980, 2000, 2020], yticks=[-0.5, 0, 0.5, 1.0, 1.5, 2.0],
                  grid=False)
    c.segment((1880, 0), (2026, 0), color="muted", width=0.4)
    c.region([(y, GISTEMP[y] + CI95[y]) for y in CY] + [(y, GISTEMP[y] - CI95[y]) for y in reversed(CY)],
             color="muted", k=0.7)
    c.curve([(y, GISTEMP[y]) for y in YS], color="series1", width=0.9)
    my = sorted(BOX_LAM)
    c.curve([(y, BOX_LAM[y]) for y in my], color="series2", width=1.1, dash="dashed")
    c.curve([(y, BOX_DEEP[y]) for y in my], color="series2", width=1.3)
    c.label((2019, BOX_LAM[2019]), r"\lambda_\mathrm{c}", pos="right", color="series2")
    c.label((2005, 0.66), r"\lambda_\mathrm{c} + \kappa_\mathrm{o}", pos="right", color="series2")
    c.text((1890, 1.6), "GISTEMP", pos="right", color="series1")
    c.segment((PINA, BOX_DEEP[PINA] - 0.03), (PINA, BOX_DEEP[PINA] - 0.09), color="ink", width=0.4)
    c.text((PINA, BOX_DEEP[PINA] - 0.10), "Pinatubo", pos="below")
