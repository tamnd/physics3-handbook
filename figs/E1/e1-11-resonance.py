"""E1, Chapter 11, fig:lac-resonance. A series RLC circuit with L = 10 mH, C = 1.0 uF (w0 = 1.00e4 rad/s), driven at
w, for R = 50 ohm (Q = 2, dashed), 10 ohm (Q = 10, colour) and 2.0 ohm (Q = 50, solid), on a log scale of w/w0 from
0.25 to 4. (a) I0/(V0/R) = 1/sqrt(1 + Q^2 (x - 1/x)^2), eq:lac-resonance. The bar is the bandwidth R/L = 1000 rad/s of
the circuit with Q = 10, between its half-power points w_- = 9512 and w_+ = 10512 rad/s, where the curve crosses
1/sqrt(2). (b) The lag phi of the current, tan phi = Q (x - 1/x); it is +-45 degrees at the half-power points.

The curves are the exact formulas. The dots come from the run of figsim's sims/E1/rlc (RK4 from rest, read after the
swing has settled), copied here until that simulation is on main; they agree with the formulas to 1e-3."""

import math

import numpy as np
from _e1_11_ac import L, R, W0, i_ratio, lag_deg

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

QS = [(2, "ink", "dashed", style.VECTOR), (10, "accent", "solid", style.CURVE), (50, "ink", "solid", style.VECTOR)]
SIM_X = [0.25, 0.50, 0.758, 0.891, 0.955, 1.000, 1.047, 1.097, 1.260, 1.516, 2.00, 4.00]
SIM_I0 = {     # amperes, with V0 = 1 V: the peak V0/R is 0.02, 0.1 and 0.5 A
    2: [0.0026433, 0.0063246, 0.013299, 0.018148, 0.019667, 0.02, 0.019667, 0.018756, 0.014628, 0.010088, 0.0063246,
        0.0026433],
    10: [0.0026657, 0.0066519, 0.017529, 0.039646, 0.073427, 0.1, 0.073427, 0.047531, 0.020972, 0.011604, 0.0066519,
         0.0026657],
    50: [0.0026666, 0.0066661, 0.017793, 0.043025, 0.10572, 0.5, 0.10572, 0.053712, 0.021429, 0.01168, 0.0066661,
         0.0026666]}
SIM_LAG = {
    2: [-82.41, -71.57, -48.32, -24.85, -10.48, 0, 10.48, 20.31, 43.00, 59.71, 71.57, 82.41],
    10: [-88.47, -86.19, -79.90, -66.64, -42.75, 0, 42.75, 61.62, 77.89, 83.34, 86.19, 88.47],
    50: [-89.69, -89.24, -87.96, -85.06, -77.79, 0, 77.79, 83.83, 87.54, 88.66, 89.24, 89.69]}
PEAK = {2: 0.02, 10: 0.1, 50: 0.5}
for q in (2, 10, 50):
    # the simulated x are rounded to 3 or 4 figures, so compare with the formula at a tolerance of a few 1e-3
    assert np.allclose(np.array(SIM_I0[q]) / PEAK[q], i_ratio(SIM_X, q), rtol=3e-3, atol=2e-3)
    assert np.allclose(SIM_LAG[q], lag_deg(SIM_X, q), atol=0.6)
G = R / (2 * L)
WM, WP = math.sqrt(W0 ** 2 + G ** 2) - G, math.sqrt(W0 ** 2 + G ** 2) + G
assert (round(WM), round(WP), round(WP - WM)) == (9512, 10512, 1000)
assert abs(float(i_ratio(WM / W0, 10)) - 1 / math.sqrt(2)) < 1e-12 and abs(float(lag_deg(WP / W0, 10)) - 45) < 1e-9

LX = np.linspace(math.log10(0.25), math.log10(4), 801)
XT = [0.25, 0.5, 1, 2, 4]

ALT = ("Two graphs against omega over omega 0 on a log scale from 0.25 to 4. The first shows the amplitude of the "
       "current over its peak value. All three curves reach 1 at omega 0. The curve for Q equal to 2 is a broad hump, "
       "the curve for Q equal to 10 a narrower peak, and the curve for Q equal to 50 a tall thin spike. A horizontal "
       "bar at 0.71 marks the width of the peak for Q equal to 10. The second graph shows the lag of the current, "
       "from minus 90 degrees at low frequency through zero at omega 0 to plus 90 degrees at high frequency. The "
       "larger Q is, the steeper the step. Dots from a numerical solution lie on all the curves.")


def axes(f, y, yticks, yticklabels=None):
    f.axes(r"\omega/\omega_0", y, xticks=[math.log10(x) for x in XT], xticklabels=[f"{x:g}" for x in XT],
           yticks=yticks, yticklabels=yticklabels, over=(0.25, 0.15))


@figure("e1-11-resonance", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def resonance(a, b):
    fa = ph.Frame(a, (LX[0], LX[-1]), (0, 1.1), box=(0, 0, 2.0, 1.8))
    axes(fa, r"I_0/(V_0/R)", [0, 0.5, 1 / math.sqrt(2), 1], ["0", "0.5", "0.71", "1"])
    fb = ph.Frame(b, (LX[0], LX[-1]), (-90, 90), box=(0, 0, 2.0, 1.8))
    axes(fb, r"\varphi\;(^\circ)", [-90, -45, 0, 45, 90])
    for q, col, dash, w in QS:
        fa.curve((LX, i_ratio(10 ** LX, q)), color=col, dash=dash, width=w)
        fb.curve((LX, lag_deg(10 ** LX, q)), color=col, dash=dash, width=w)
        lx = np.log10(SIM_X)
        for k in range(len(SIM_X)):
            fa.point(lx[k], SIM_I0[q][k] / PEAK[q], color=col, r=1.6)
            fb.point(lx[k], SIM_LAG[q][k], color=col, r=1.6)
    y = 1 / math.sqrt(2)
    a.path([fa(math.log10(WM / W0), y), fa(math.log10(WP / W0), y)], color="accent", width=2.2)
    tip = fa(math.log10(1.45), 0.80)
    a.segment(fa(math.log10(WP / W0), y), tip, color="accent", width=0.5)
    a.label(tip, r"\Delta\omega = R/L", pos="right", color="accent")
    a.label(fa(math.log10(1.6), i_ratio(1.6, 2)), "Q = 2", pos="above right")
    a.label(fa(math.log10(0.82), float(i_ratio(0.82, 10))), "Q = 10", pos="left", color="accent")
    a.label(fa(0, 1.02), "Q = 50", pos="above")
    a.caption = "the current"
    b.caption = "the lag of the current"
