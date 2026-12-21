"""A1, Chapter 2, fig:ems-pinhole-readings. Simulated readings of the pinhole part of lab:ems-shadows: the diameter of
the pinhole image of the Sun against the distance from the hole, the straight line fitted to them, and the line of
the true angular size of the Sun on 15 October 2027 through the size of the hole of the model (dashed).

The readings are made as in the calculation script pin.py: the image theta x + a for theta = 0.009326 rad (0.534
degrees, JPL Horizons for that day) and a hole a = 1.0 mm, at x = 0.50 to 3.00 m, plus a normal error of 0.3 mm from
the fixed seed 2027101502, rounded to 0.1 mm. The program checks them against the table of the lab and checks the fit
of the text: the slope 9.08 mm/m, the intercept 1.4 mm, and the angular size 0.520 degrees with the uncertainty 0.007
degrees. The uncertainty of the slope from the scatter is 0.1247 mm/m, which rounds to 0.12 mm/m, as in
the text.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

THETA = 0.009326                        # the angular size of the Sun on 15 October 2027, rad
HOLE = 1.0                              # the hole of the model, mm
XS = np.array([0.50, 1.00, 1.50, 2.00, 2.50, 3.00])
READ = np.round(THETA * XS * 1000 + HOLE + np.random.default_rng(2027101502).normal(0, 0.3, len(XS)), 1)
TABLE = [5.7, 10.6, 15.3, 19.2, 24.1, 28.6]
assert np.allclose(READ, TABLE, atol=1e-9)
assert round(math.degrees(THETA), 3) == 0.534

FIT = ph.linear_fit(XS, READ)           # unweighted: the uncertainties come from the scatter
assert round(FIT.slope, 2) == 9.08 and round(FIT.slope_err, 2) == 0.12 and round(FIT.intercept, 1) == 1.4
assert round(math.degrees(FIT.slope / 1000), 3) == 0.520 and round(math.degrees(FIT.slope_err / 1000), 3) == 0.007

ALT = ("A graph of simulated readings, not measurements: the diameter of the pinhole image of the Sun, in "
       "millimetres, against the distance of the card from the hole, from 0.5 to 3 metres. The six dots, 5.7, 10.6, "
       "15.3, 19.2, 24.1 and 28.6 millimetres, lie close to a straight line with the slope 9.08 millimetres per "
       "metre, plus or minus 0.12, and the intercept 1.4 millimetres. A dashed line with the slope of the true "
       "angular size of the Sun, 0.534 degrees, starts at 1.0 millimetre at zero distance and ends a little above "
       "the fitted line.")


@figure("a1-02-pinhole-readings", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def pinhole_readings(c):
    x0, x1, y0, y1 = 0.0, 3.3, 0.0, 32.0
    ph.plot_frame(c, x0, x1, y0, y1, x="x", xunit="m", y="d", yunit="mm", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3],
                  xticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5", "3.0"], yticks=[0, 10, 20, 30])
    c.path([(0.0, HOLE), (3.2, HOLE + THETA * 1000 * 3.2)], color="ink", width=0.7, dash="dashed")
    c.path([(0.0, FIT(0.0)), (3.2, FIT(3.2))], color="accent", width=1.2)
    ph.errorbars(c, XS, READ, r=1.9)
    # a small legend in the upper left
    lx, ly = 0.15, 28.5
    c.path([(lx, ly), (lx + 0.3, ly)], color="accent", width=1.2)
    c.text((lx + 0.3, ly), "fit, slope 9.08(12) mm/m", pos="right", gap=3)
    c.path([(lx, ly - 4.2), (lx + 0.3, ly - 4.2)], color="ink", width=0.7, dash="dashed")
    c.text((lx + 0.3, ly - 4.2), "true angular size 0.534°", pos="right", gap=3)
