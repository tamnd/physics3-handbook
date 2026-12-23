"""E3, Chapter 5, fig:pol-lab-fit. The simulated readings of tbl:pol-lab-readings (not a measurement): the phone
behind the sheet at theta = 0, 15, ..., 180 degrees reads E_v = 386.5, 371.9, 311.7, 223.7, 123.1, 44.2, 5.0, 17.3,
78.0, 168.3, 267.4, 349.6, 382.1 lx, each with the error 1 % + 0.1 lx of the simulation (the error bars). The curve
is the fit of eq:pol-lab-model, E_v = E_s cos^2(theta - theta_0) + E_d with E_s = 385 lx, theta_0 = 4.0 degrees and
E_d = 3.20 lx; at 90 degrees it gives 385 cos^2 86 + 3.20 = 5.07 lx (asserted), close to the reading 5.0 lx.
(a) 0 to 180 degrees, ticks every 30 degrees, E_v from 0 to 400 lx.
(b) 60 to 120 degrees, E_v from 0 to 20 lx at the same height on the page: a scale 20 times larger than (a)
(asserted, the panels share one scale). The dashed line is the fitted dark level E_d = 3.20 lx, the dotted line the
room light E_r = 2.63 lx, the mean of 2.7, 2.7 and 2.5 lx (asserted). Only the readings at 90 and 105 degrees lie
below 20 lx; the curve is cut where it leaves the panel.
"""

import math

import numpy as np

from _e3_04 import leader
from _e3_05 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

THETA = np.arange(0, 181, 15)
EV = np.array([386.5, 371.9, 311.7, 223.7, 123.1, 44.2, 5.0, 17.3, 78.0, 168.3, 267.4, 349.6, 382.1])
ERR = 0.01 * EV + 0.1
ES, TH0, ED = 385.0, 4.0, 3.20
ER = round((2.7 + 2.7 + 2.5) / 3, 2)
assert len(THETA) == len(EV) == 13 and ER == 2.63


def model(t):
    return ES * math.cos(math.radians(t - TH0)) ** 2 + ED


assert abs(model(90) - 5.07) < 0.01
# the readings scatter about the curve by no more than about their errors
assert max(abs(EV - np.array([model(t) for t in THETA])) / ERR) < 2.0

HA, HB = 400.0, 20.0                  # the tops of the two panels, in lx
BOX_H = 2.0                           # the same height on the page for both
KA, KB = BOX_H / HA, BOX_H / HB
assert abs(KB / KA - 20.0) < 1e-12

ALT = ("Two graphs of simulated readings, not a measurement: the illuminance read by the phone behind the sheet, in "
       "lux, against the angle theta of the phone. (a) From 0 to 180 degrees: thirteen dots with small error bars "
       "start near 386 lux, fall to about 5 lux at 90 degrees and rise back to 382 lux at 180 degrees. A fitted curve, "
       "385 times cos squared of theta minus 4 degrees, plus 3.2 lux, runs through them. (b) The part from 60 to 120 "
       "degrees on a scale 20 times larger, from 0 to 20 lux: the bottom of the curve with the readings at 90 and 105 "
       "degrees, a dashed line at the fitted dark level of 3.20 lux and a dotted line at the room light of 2.63 lux "
       "just below it.")


def _cut(frame, t0, t1, ymax):
    ts = np.linspace(t0, t1, 1201)
    ys = np.array([model(t) for t in ts])
    keep = ys <= ymax
    return frame.pts(ts[keep], ys[keep])


@figure("e3-05-lab-fit", size=(W(1.0), 2.55), panels=2, ratios=(1.75, 1.0), share=True, alt=ALT)
def lab_fit(a, b):
    fa = ph.Frame(a, (0, 180), (0, HA), box=(0, 0, 3.0, BOX_H))
    fa.axes(r"\theta", r"E_\mathrm{v}", yunit="lx", xticks=range(0, 181, 30), yticks=range(0, 401, 100),
            xticklabels=[f"{t}^\\circ" for t in range(0, 181, 30)], over=0.22)
    fa.curve(model, 0, 180, n=360)
    fa.errorbars(THETA, EV, yerr=ERR, r=1.6, cap=2.6)
    a.text(fa(90, 352), "simulated readings", pos="center")
    leader(a, fa(50, model(50)), fa(70, 245), "fit", pos="right")
    a.caption = r"$0^\circ$ to $180^\circ$"

    fb = ph.Frame(b, (60, 120), (0, HB), box=(0, 0, 1.6, BOX_H))
    assert abs(fb.ky / fa.ky - 20.0) < 1e-12
    fb.axes(r"\theta", r"E_\mathrm{v}", yunit="lx", xticks=range(60, 121, 15), yticks=range(0, 21, 5),
            xticklabels=[f"{t}^\\circ" if t % 30 == 0 else "" for t in range(60, 121, 15)], over=0.22)
    b.path(_cut(fb, 60, 120, HB), color="accent", width=style.CURVE)
    keep = EV + ERR <= HB
    assert list(THETA[keep]) == [90, 105]
    fb.errorbars(THETA[keep], EV[keep], yerr=ERR[keep], r=1.6, cap=2.6)
    b.segment(fb(60, ED), fb(120, ED), color="ink", width=style.CTRL, dash="dashed")
    b.segment(fb(60, ER), fb(120, ER), color="muted", width=style.CTRL, dash="dotted")
    # the labels on the right, where the curve is far above 20 lx
    assert min(model(t) for t in range(110, 121)) > 1.5 * HB
    b.label(fb(114, ED), r"E_\mathrm{d}", pos="above", gap=1.6)
    b.label(fb(114, ER), r"E_\mathrm{r}", pos="below", gap=1.6)
    b.caption = "scale 20 times larger"
