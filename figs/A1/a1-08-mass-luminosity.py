"""A1, Chapter 8, fig:hrd-mass-luminosity. Luminosity against mass, both on log scales, for the 190 stars of the
detached eclipsing binaries of Torres, Andersen and Gimenez (2010), with the errors of the list (log L directly, the
mass as sigma / (M ln 10)). Filled dots: the 180 stars of the main sequence; hollow circles: the 4 stars of low gravity
(log g < 3.5) and the 6 pre-main-sequence stars, left out of the fit. The line is the least-squares fit of
lab:hrd-mass-luminosity, log L = 0.074 + 3.857 log M, drawn over the range of the masses. The cross is the Sun.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

S = t.binaries()
MS = [r for r in S if r["ms"]]
OFF = [r for r in S if not r["ms"]]
LOW = [r for r in OFF if not r["pms"]]
assert len(MS) == 180 and len(LOW) == 4 and len(OFF) - len(LOW) == 6
A, B, SCAT, SIG = t.ml_fit()
assert abs(A - 3.857) < 0.001 and abs(B - 0.074) < 0.001 and abs(SCAT - 0.161) < 0.001 and abs(SIG - 0.032) < 0.001
LN10 = math.log(10)
MT = [0.2, 0.5, 1, 2, 5, 10, 20]
LT = [-2, 0, 2, 4, 6]

ALT = ("A graph of luminosity against mass, both in solar units on log scales, the mass from 0.15 to 35 and the "
       "luminosity from 0.001 to a million. The filled dots of the main sequence lie along a straight rising line, "
       "from about 0.005 solar luminosities at 0.2 solar masses to about 100 000 at 27 solar masses, close to the "
       "fitted line of slope 3.86. The Sun, a cross, sits on the line at 1 and 1. A few hollow circles lie above the "
       "line near 1 to 3 solar masses: the stars that are leaving the main sequence and the stars still contracting. "
       "The error bars are smaller than the dots for most stars.")


def lg(x: float) -> float:
    return math.log10(x)


@figure("a1-08-mass-luminosity", size=(4.25, 3.4), aspect="auto", alt=ALT)
def mass_luminosity(c):
    f = ph.Frame(c, (lg(0.15), lg(35)), (-3.0, 6.0), box=(0.0, 0.0, 3.6, 3.0))
    f.axes(r"M/M_\odot", r"L/L_\odot", "", "", xticks=[lg(x) for x in MT], xticklabels=[str(x) for x in MT],
           yticks=LT, yticklabels=[r"10^{-2}", "1", r"10^{2}", r"10^{4}", r"10^{6}"], grid=False, over=(0.2, 0.15))
    x0, x1 = lg(0.2), lg(28)
    c.path([f(x0, B + A * x0), f(x1, B + A * x1)], color="ink", width=style.VECTOR)
    c.label(f(lg(6), B + A * lg(6)), r"L \propto M^{3.86}", pos="below right", gap=4, color="ink", halo=True)
    for group, hollow, col in ((MS, False, "series1"), (OFF, True, "series2")):
        f.errorbars([lg(r["mass"]) for r in group], [r["log_l"] for r in group],
                    yerr=[r["log_l_error"] for r in group],
                    xerr=[r["mass_error"] / (r["mass"] * LN10) for r in group], color=col, r=1.3, cap=1.5,
                    hollow=hollow)
    p = f(0, 0)
    c.path([p + (-0.07, 0), p + (0.07, 0)], color="ink", width=style.VECTOR)
    c.path([p + (0, -0.07), p + (0, 0.07)], color="ink", width=style.VECTOR)
    c.text(p, "Sun", pos="below right", gap=4, size="footnotesize", halo=True)
