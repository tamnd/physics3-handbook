"""T1, Chapter 12, fig:phs-slope. The slope of the curve of the vapour pressure of water, and the ideal form against it.

From the rows of data/T1/nist-webbook-fluids/extract/water-saturation.csv, one each kelvin from 274.15 K to
646.15 K. (a) The slope dp/dT of eq:phs-clapeyron, L/(T dv) with L = h_v - h_l and dv = 1/rho_v - 1/rho_l, as a line,
and the slope of the pressures between neighbouring rows, (p2 - p1)/(1 K) at the middle temperature, as dots every
twenty rows; the scale is one of powers of ten. (b) The slope of the ideal form eq:bol-cc-slope, L M p/(R T^2),
divided by L/(T dv), which is p M dv/(R T), the name of its axis. Asserted: at 373.15 K the slope of
eq:phs-clapeyron is 3619.4 Pa/K and the central difference 3619 Pa/K, the ideal slope 3561.1 Pa/K, and the ratio
0.9839; the ratio is 0.8976 at 473.15 K and 0.112 at 646.15 K.
"""

import math

from _t1_12 import MW, R, W, at

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def exact(r):
    return (r["h_v"] - r["h_l"]) * 1e3 / (r["T_K"] * (1 / r["rho_v"] - 1 / r["rho_l"]))


def ideal(r):
    return (r["h_v"] - r["h_l"]) * 1e3 * MW * r["p_MPa"] * 1e6 / (R * r["T_K"] ** 2)


R100 = at(W, 373.15)
assert round(exact(R100), 1) == 3619.4 and round(ideal(R100), 1) == 3561.1
assert round((at(W, 374.15)["p_MPa"] - at(W, 372.15)["p_MPa"]) * 1e6 / 2) == 3619
assert round(ideal(R100) / exact(R100), 4) == 0.9839
assert round(ideal(at(W, 473.15)) / exact(at(W, 473.15)), 4) == 0.8976
assert round(ideal(at(W, 646.15)) / exact(at(W, 646.15)), 3) == 0.112

XS = [r["T_K"] - 273.15 for r in W]
CHORDS = [((a["T_K"] + b["T_K"]) / 2 - 273.15, (b["p_MPa"] - a["p_MPa"]) * 1e6) for a, b in zip(W, W[1:])][9::20]

ALT = ("Two graphs against the temperature in degrees Celsius, from 0 to 400. (a) The slope of the curve of the "
       "vapour pressure of water, in pascals per kelvin, on a scale of powers of ten from 10 to a million. The line "
       "from the Clausius-Clapeyron equation rises from about 47 at 1 degree to about 3600 at 100 degrees and "
       "about 260000 at 373 degrees. The dots, the slope between neighbouring rows of the data, lie on the line. "
       "(b) The slope of the ideal form divided by the true slope. It starts near 1, is 0.98 at 100 degrees, 0.90 "
       "at 200 degrees and 0.66 at 300 degrees, and falls fast to 0.11 at 373 degrees.")


@figure("t1-12-slope", size=(FULL, 2.3), panels=2, alt=ALT)
def slope(a, b):
    f = ph.Frame(a, (0, 400), (1, 6), box=(0, 0, 2.0, 1.6))
    f.axes(r"\theta", r"\mathrm{d}p/\mathrm{d}T", r"^\circ\mathrm{C}", r"\mathrm{Pa/K}",
           xticks=[0, 100, 200, 300, 400], yticks=[1, 2, 3, 4, 5, 6],
           yticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"], grid=True, over=0.12)
    f.curve((XS, [math.log10(exact(r)) for r in W]), color="series1")
    for x, s in CHORDS:
        f.point(x, math.log10(s), color="series5", r=1.6)
    a.caption = "slope"
    g = ph.Frame(b, (0, 400), (0, 1.1), box=(0, 0, 2.0, 1.6))
    g.axes(r"\theta", r"pM\,\Delta v/(RT)", r"^\circ\mathrm{C}", "", xticks=[0, 100, 200, 300, 400],
           yticks=[0, 0.25, 0.5, 0.75, 1.0], grid=True, over=0.12)
    g.curve((XS, [ideal(r) / exact(r) for r in W]), color="series2")
    b.caption = "ideal over true"
