"""A1, Chapter 8, fig:hrd-colour-temperature. Two colours against the effective temperature, on a log scale with the
temperature growing to the left. Dots: the mean dwarfs of Pecaut and Mamajek (2013) from O3 V to M8 V, B-V (filled)
and Gaia BP-RP (hollow; the table gives BP-RP from B9 V down). Solid line: the B-V of a black body through the
Bessell B and V bands in the Vega system (bb_colour of _a1_08, with the passbands and zero points of
data/A1/passbands). Dashed line: the fit of Ballesteros (2012), eq:hrd-ballesteros.

The program checks the numbers of the text: the black body has B-V = 0.60 at 5772 K; the fit gives 10 125 K for
B-V = 0 and 3794 K for B-V = 1.5; B-V of the dwarfs grows by only 0.11 from M0 V to M3 V (3850 K to 3430 K) while
BP-RP grows by 0.66.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (math.log10(45000), math.log10(2500)), (-0.6, 5.0)
BOX = (0.0, 0.0, 4.0, 2.9)
TT = (40000, 20000, 10000, 5000, 3000)
D = t.dwarfs()

BB = [(x, t.bb_colour("B", "V", 10 ** x)) for x in np.linspace(XR[1], XR[0], 40)]
assert abs(t.bb_colour("B", "V", t.T_SUN) - 0.60) < 0.01
assert round(t.ballesteros(0.0)) == 10125 and round(t.ballesteros(1.5)) == 3794
assert round(t.dwarf("M3V")["bv"] - t.dwarf("M0V")["bv"], 2) == 0.11
assert round(t.dwarf("M3V")["bprp"] - t.dwarf("M0V")["bprp"], 2) == 0.66
assert 0.12 < t.bb_colour("B", "V", 9700) - t.dwarf("A0V")["bv"] < 0.16
assert all(t.bb_colour("B", "V", d["teff"]) < d["bv"] for d in D if d["teff"] < 5000)

ALT = ("A graph of colour, from minus 0.6 to 5, against temperature on a log scale from 45 000 kelvin at the left to "
       "2500 kelvin at the right. Filled blue dots, the B minus V of main-sequence stars, rise slowly from minus "
       "0.33 at 45 000 kelvin to 0.65 at 5770 kelvin and about 1.4 at 3850 kelvin, then level off near 1.5 before "
       "rising again to 2.15 at 2570 kelvin. A solid line for a black body lies a little above the dots of the "
       "hot stars, about 0.14 above at 9700 kelvin, and below the dots of the cool stars. A dashed line, "
       "a fitted formula, follows the dots from 10 000 kelvin down to 3800 kelvin. Hollow amber circles, the Gaia "
       "BP minus RP of the same stars from 10 700 kelvin down, rise steadily and steeply, from minus 0.12 to 4.9.")


@figure("a1-08-colour-temperature", size=(4.25, 3.2), aspect="auto", alt=ALT)
def colour_temperature(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"T", r"\text{colour}", r"\mathrm{K}", "", xticks=[math.log10(x) for x in TT],
           xticklabels=[r"40\,000", r"20\,000", r"10\,000", "5000", "3000"], yticks=[0, 1, 2, 3, 4, 5],
           over=(0.2, 0.15))
    c.path([f(*p) for p in BB], color="ink", width=style.VECTOR)
    xs = np.linspace(math.log10(10500), math.log10(3700), 40)
    bvs = np.linspace(-0.02, 1.62, 200)
    fit = sorted((math.log10(t.ballesteros(b)), b) for b in bvs)
    fit = [(x, b) for x, b in fit if xs[-1] <= x <= xs[0]]
    c.path([f(*p) for p in fit], color="ink", width=style.VECTOR, dash="dashed")
    for d in D:
        x = math.log10(d["teff"])
        c.point(f(x, d["bv"]), color="series1", r=1.5)
        if d["bprp"] is not None:
            c.point(f(x, d["bprp"]), color="series2", r=1.7, hollow=True)
    c.label(f(math.log10(3000), t.dwarf("M4V")["bprp"]), r"G_\mathrm{BP} - G_\mathrm{RP}", pos="above left",
            gap=3, color="series2", size="footnotesize")
    c.label(f(math.log10(16000), -0.2), r"B - V", pos="above", gap=4, color="series1", size="footnotesize")
    c.text(f(math.log10(30000), 2.6), "black body", pos="right", gap=0, size="footnotesize")
    c.path([f(math.log10(30000), 2.6) + (-0.35, 0), f(math.log10(30000), 2.6) + (-0.05, 0)], color="ink",
           width=style.VECTOR)
    c.text(f(math.log10(30000), 2.15), "fit of Ballesteros", pos="right", gap=0, size="footnotesize")
    c.path([f(math.log10(30000), 2.15) + (-0.35, 0), f(math.log10(30000), 2.15) + (-0.05, 0)], color="ink",
           width=style.VECTOR, dash="dashed")
