"""E3, Chapter 8, fig:coh-lab-visibility. The simulated readings of tbl:coh-lab-led and tbl:coh-lab-laser, not a
measurement, against the curve of eq:coh-lab-gauss,

    V = V0 exp[-(pi dsigma x)^2 / (4 ln 2)],  x = 2 m,  V0 = 0.90,

with m the move of the mirror from equal paths and x the path difference.
- (a) the red LED of the data sheet: lambda = 630 nm, dlambda = 20 nm, dsigma = dlambda / lambda^2 = 0.05039 per um,
  so x_1/2 = 0.441 / dsigma = 8.75 um (m = 4.38 um) on the curve. The readings for m = -10 to 10 um in steps of 2:
  0.03 0.13 0.26 0.52 0.79 0.91 0.79 0.50 0.23 0.08 0.01. The text reads the half points by straight lines between
  the readings at half the peak, 0.91 / 2 = 0.455: m = -4.50 and 4.33 um (asserted to 0.005 um), so the half width in
  m is 4.42 um; at V = 0.455 the figure joins the half points by a line, dotted from -4.50 um to their middle and
  a double arrow (the half width) from the middle to 4.33 um.
- (b) the laser pointer: lambda = 650 nm and the coherence length l_c = 0.664 / dsigma = 0.8 mm (a Gaussian), so
  dsigma = 0.830 per mm; the readings for m = 0 to 0.6 mm in steps of 0.1: 0.91 0.83 0.63 0.38 0.19 0.09 0.03.
All readings but one lie within 0.03 of their curve (asserted); the reading at m = -8 um, 0.13, lies 0.041 above it
(asserted below 0.045), two of the errors of about 0.02 that the text gives.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

V0 = 0.90
LN2 = math.log(2)
DS_LED = 20e-3 / 0.630 ** 2                 # per um: dlambda / lambda^2 with lambda, dlambda in um
DS_LAS = 0.664 / 0.8                        # per mm, from l_c = 0.664 / dsigma
M_LED = np.arange(-10, 11, 2, dtype=float)
V_LED = np.array([0.03, 0.13, 0.26, 0.52, 0.79, 0.91, 0.79, 0.50, 0.23, 0.08, 0.01])
M_LAS = np.arange(0, 7) * 0.1
V_LAS = np.array([0.91, 0.83, 0.63, 0.38, 0.19, 0.09, 0.03])


def vis(m, ds):
    """eq:coh-lab-gauss at the move m (x = 2 m), dsigma in the inverse unit of m."""
    return V0 * np.exp(-(math.pi * ds * 2 * np.asarray(m, float)) ** 2 / (4 * LN2))


def half_point(m, v, i, j, level):
    """The m where the straight line between readings i and j crosses the level."""
    return m[i] + (level - v[i]) * (m[j] - m[i]) / (v[j] - v[i])


HALF = V_LED.max() / 2
LEFT = half_point(M_LED, V_LED, 2, 3, HALF)
RIGHT = half_point(M_LED, V_LED, 7, 8, HALF)

# ---------------------------------------------------------------------------------------------- checks
assert round(DS_LED, 5) == 0.05039 and round(0.441 / DS_LED, 2) == 8.75
assert round(DS_LAS, 3) == 0.830
assert abs(LEFT + 4.50) < 0.005 and abs(RIGHT - 4.33) < 0.005 and round((RIGHT - LEFT) / 2, 2) == 4.42
MID = (LEFT + RIGHT) / 2              # the middle of the two half points: from it to RIGHT is the half width
assert round(RIGHT - MID, 2) == 4.42 and vis(5.4, DS_LED) < 0.36   # the label right of 5.4 um clears the curve
_dev_led = np.abs(V_LED - vis(M_LED, DS_LED))
_dev_las = np.abs(V_LAS - vis(M_LAS, DS_LAS))
assert np.all(_dev_las < 0.03), _dev_las
assert np.all(np.delete(_dev_led, 1) < 0.03), _dev_led
assert 0.04 < _dev_led[1] < 0.045, _dev_led[1]

BOXW, BOXH = 3.0, 1.85

ALT = ("Two graphs of the visibility of the fringes, from 0 to 1, against the move m of the mirror from equal paths: "
       "simulated readings as dots, and the Gaussian curve of the model with a peak of 0.90. (a) The red LED, m from "
       "minus 12 to 12 micrometres. The readings rise from 0.03 at minus 10 micrometres to 0.91 at 0 and fall again "
       "to 0.01 at 10 micrometres, close to the curve. At half the peak, 0.455, a line joins the half points at minus "
       "4.50 and 4.33 micrometres: dotted on the left half, and a double arrow on the right half that marks the half "
       "width of 4.42 micrometres. (b) The laser pointer, m from 0 to 0.7 "
       "millimetres. The readings fall from 0.91 at 0 to 0.03 at 0.6 millimetres along the curve, the same shape on "
       "a scale a hundred times longer.")


@figure("e3-08-lab-visibility", size=(W(1.0), 2.3), panels=2, share=True, alt=ALT)
def lab_visibility(a, b):
    # ------------------------------------------------------------------------------------- (a) the LED
    f = ph.Frame(a, (-12, 12), (0, 1.0), box=(0, 0, BOXW, BOXH))
    f.axes(r"m\;(\mu\mathrm{m})", r"\mathcal{V}", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.5, 1], grid=False,
           yat=-12)
    ms = np.linspace(-12, 12, 481)
    f.curve((ms, vis(ms, DS_LED)), color="accent", width=style.CURVE)
    a.path([f(LEFT, HALF), f(MID, HALF)], color="muted", width=style.CTRL, dash="dotted")
    a.path([f(MID, HALF), f(RIGHT, HALF)], color="ink", width=style.CTRL, arrow="<->")
    a.label(f(5.4, HALF), r"4.42\,\mu\mathrm{m}", pos="right", gap=0)
    for m, v in zip(M_LED, V_LED):
        f.point(float(m), float(v), color="ink", r=1.8)
    a.caption = "the red LED"
    # ------------------------------------------------------------------------------------- (b) the laser
    g = ph.Frame(b, (0, 0.7), (0, 1.0), box=(0, 0, BOXW, BOXH))
    g.axes("m", r"\mathcal{V}", xunit="mm", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 0.5, 1], grid=False)
    ms = np.linspace(0, 0.7, 281)
    g.curve((ms, vis(ms, DS_LAS)), color="accent", width=style.CURVE)
    for m, v in zip(M_LAS, V_LAS):
        g.point(float(m), float(v), color="ink", r=1.8)
    b.caption = "the laser pointer"
