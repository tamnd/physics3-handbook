"""E1, Chapter 11, fig:lac-resonance. A series RLC circuit with L = 10 mH, C = 1.0 uF (w0 = 1.00e4 rad/s), driven at
w, for R = 50 ohm (Q = 2, dashed), 10 ohm (Q = 10, colour) and 2.0 ohm (Q = 50, solid), on a log scale of w/w0 from
0.25 to 4. (a) I0/(V0/R) = 1/sqrt(1 + Q^2 (x - 1/x)^2), eq:lac-resonance. The bar is the bandwidth R/L = 1000 rad/s of
the circuit with Q = 10, between its half-power points w_- = 9512 and w_+ = 10512 rad/s, where the curve crosses
1/sqrt(2). (b) The lag phi of the current, tan phi = Q (x - 1/x); it is +-45 degrees at the half-power points.

The curves are the exact formulas. The dots are every tenth point of sims/E1/rlc/out/resonance.csv (RK4 from rest,
read after the swing has settled); the figure checks the run against the formulas and the half-power points of
summary.json against sqrt(w0^2 + g^2) -+ g."""

import json
import math
import os

import numpy as np
from _e1_11_ac import C, L, R, W0, i_ratio, lag_deg

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "rlc", "out")
QS = [(2, "ink", "dashed", style.VECTOR), (10, "accent", "solid", style.CURVE), (50, "ink", "solid", style.VECTOR)]
PEAK = {2: 0.02, 10: 0.1, 50: 0.5}     # V0/R in amperes, with V0 = 1 V

with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
    RUN = json.load(fh)
assert RUN["l"] == L and RUN["c"] == C and RUN["v0"] == 1 and abs(RUN["omega0"] - W0) < 1e-9
TABLE = ph.read_table(os.path.join(OUT, "resonance.csv"))
SIM = {}
for q in (2, 10, 50):
    rows = TABLE["q"] == q
    x, i0, lag = TABLE["omega_over_omega0"][rows], TABLE["i0"][rows], TABLE["lag_deg"][rows]
    assert len(x) == 121 and abs(x[0] - 0.25) < 1e-9 and abs(x[60] - 1) < 1e-9 and abs(x[-1] - 4) < 1e-9
    # the run agrees with the exact columns of the program; the CSV rounds x to 6 figures, so the formulas of
    # eq:lac-resonance and tan phi = Q (x - 1/x) at the printed x agree to a few 1e-5 and a few 1e-3 degrees
    assert np.allclose(i0, TABLE["i0_exact"][rows], rtol=1e-6)
    assert np.allclose(lag, TABLE["lag_exact_deg"][rows], atol=1e-4)
    assert np.allclose(i0 / PEAK[q], i_ratio(x, q), atol=1e-4) and np.allclose(lag, lag_deg(x, q), atol=0.01)
    SIM[q] = (x[::10], i0[::10] / PEAK[q], lag[::10])
    curve = next(c for c in RUN["curves"] if c["q"] == q)
    assert abs(curve["r"] * PEAK[q] - 1) < 1e-12 and abs(curve["q_fwhm"] - q) < 1e-5
G = R / (2 * L)
WM, WP = math.sqrt(W0 ** 2 + G ** 2) - G, math.sqrt(W0 ** 2 + G ** 2) + G
assert (round(WM), round(WP), round(WP - WM)) == (9512, 10512, 1000)
assert abs(float(i_ratio(WM / W0, 10)) - 1 / math.sqrt(2)) < 1e-12 and abs(float(lag_deg(WP / W0, 10)) - 45) < 1e-9
Q10 = next(c for c in RUN["curves"] if c["q"] == 10)
assert abs(Q10["omega1"] - WM) < 1e-3 and abs(Q10["omega2"] - WP) < 1e-3 and abs(Q10["width"] - R / L) < 1e-3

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
        x, ratio, lag = SIM[q]
        for k in range(len(x)):
            fa.point(math.log10(x[k]), ratio[k], color=col, r=1.6)
            fb.point(math.log10(x[k]), lag[k], color=col, r=1.6)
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
