"""T1, Chapter 12, fig:phs-curve. The vapour pressure of water from the two integrated forms, against the NIST data.

The data are the rows of data/T1/nist-webbook-fluids/extract/water-saturation.csv from 274.15 K to 473.15 K. Both
forms start at the normal boiling point T0 = 373.124 K and 101.325 kPa (_t1_12): p_const is eq:bol-cc with
L0 = 2256.4 kJ/kg, and p_lin is eq:phs-cc-linear with lam = -2.65 kJ/(kg K). (a) The pressure on a scale of powers of
ten: the data as dots at 1 °C and every 10 °C from 10 °C to 200 °C, and the two forms as lines. (b) The error of each
form in percent, 100 (p_form/p_data - 1), at each row: the constant latent heat dashed and the linear one solid.
Asserted: the errors at 1 °C, +36.0 and +0.47 percent, at 20 °C, +21.4 and +1.26, and at 200 °C, +4.0 and -10.47.
"""

import math

from _t1_12 import W, at, p_const, p_lin

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ROWS = [r for r in W if r["T_K"] < 473.2]


def err(fn, r):
    return 100 * (fn(r["T_K"]) / (r["p_MPa"] * 1e6) - 1)


for t, ec, el in ((274.15, 36.0, 0.47), (293.15, 21.4, 1.26), (473.15, 4.0, -10.47)):
    assert round(err(p_const, at(W, t)), 1) == ec and round(err(p_lin, at(W, t)), 2) == el

XS = [r["T_K"] - 273.15 for r in ROWS]
DOTS = [r for r in ROWS if abs((r["T_K"] - 273.15) % 10) < 1e-6 or abs(r["T_K"] - 274.15) < 1e-6]

ALT = ("Two graphs against the temperature in degrees Celsius, from 0 to 200. (a) The vapour pressure of water in "
       "pascals, on a scale of powers of ten from 100 pascals to 10 megapascals. The dots of the data rise from "
       "657 pascals at 1 degree to 1.55 megapascals at 200 degrees. The two lines of the integrated forms lie on "
       "the dots near 100 degrees; at the ends the line with a constant latent heat lies a little above them. "
       "(b) The error of each form in percent. The dashed line, with a constant latent heat, starts at plus 36 "
       "percent at 1 degree, falls to zero at 100 degrees, dips a little below and rises to plus 4 at 200 "
       "degrees. The solid line, with a latent heat that falls with the temperature, stays within 2 percent from "
       "1 to 120 degrees and falls to minus 10.5 percent at 200 degrees.")


@figure("t1-12-curve", size=(FULL, 2.3), panels=2, alt=ALT)
def curve(a, b):
    f = ph.Frame(a, (0, 200), (2, 7), box=(0, 0, 2.0, 1.6))
    f.axes(r"\theta", r"p", r"^\circ\mathrm{C}", r"\mathrm{Pa}", xticks=[0, 50, 100, 150, 200],
           yticks=[2, 3, 4, 5, 6, 7], yticklabels=["10^2", "10^3", "10^4", "10^5", "10^6", "10^7"], grid=True,
           over=0.12)
    f.curve((XS, [math.log10(p_const(r["T_K"])) for r in ROWS]), color="series5", dash="dashed")
    f.curve((XS, [math.log10(p_lin(r["T_K"])) for r in ROWS]), color="series1")
    for r in DOTS:
        f.point(r["T_K"] - 273.15, math.log10(r["p_MPa"] * 1e6), color="ink", r=1.5)
    a.caption = "pressure"
    g = ph.Frame(b, (0, 200), (-15, 40), box=(0, 0, 2.0, 1.6))
    g.axes(r"\theta", r"\delta p/p", r"^\circ\mathrm{C}", r"\%", xticks=[0, 50, 100, 150, 200],
           yticks=[-10, 0, 10, 20, 30, 40], grid=True, over=0.12)
    b.path([g(0, 0), g(200, 0)], color="ink", width=style.CONSTR)
    g.curve((XS, [err(p_const, r) for r in ROWS]), color="series5", dash="dashed")
    g.curve((XS, [err(p_lin, r) for r in ROWS]), color="series1")
    b.label(g(25, err(p_const, at(W, 298.15))), r"L_0", pos="above right", gap=3, color="series5")
    b.label(g(150, err(p_lin, at(W, 423.15))), r"\lambda", pos="below left", gap=3, color="series1")
    b.caption = "error"
