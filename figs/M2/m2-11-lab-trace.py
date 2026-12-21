"""M2, Chapter 11, fig:wsp-lab-trace. The frequency against time that the app shows for run 2 of the simulated
readings of lab:wsp-doppler-swing: one value each 0.04 s with a random error of 1.5 Hz (_m2_11f.app_trace), computed,
not recorded. The curve is the model with the speed u_D = 6.18 m/s that the shift gives and the period 1.46 s from
the count: the phone on a circle of radius u_D T/(2 pi), the recording phone 4.0 m from the axis, with the delay of
the sound. On this curve the falls (0.56 s) are faster than the rises (0.90 s), one period of 1.46 s in all: from
the largest to the smallest frequency the phone passes the near side of the circle, where the line of sight turns
fast, and from the smallest to the largest the far side."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11f import F_TRUE, PHASE, RUN, T_SHOW, app_trace, heard

ALT = ("Simulated readings, not a measurement: the frequency heard against time from 0 to 4.4 seconds. About a "
       "hundred dots follow a curve that rises and falls three times, between about 3930 and 4075 hertz, with a "
       "period of 1.46 seconds. The curve falls faster than it rises. Dashed lines mark the largest frequency f max, "
       "the smallest f min and the tone f of 4000.6 hertz, and a double arrow marks one period T between two "
       "maxima.")


@figure("m2-11-lab-trace", size=(FULL, 2.5), alt=ALT)
def trace(c):
    f = ph.Frame(c, (0, T_SHOW), (3900, 4100), box=(0, 0, 8.0, 3.0))
    f.axes("t", "f'", "s", "Hz", xticks=[0, 1, 2, 3, 4], yticks=[3900, 3950, 4000, 4050, 4100], grid=False)
    T = RUN["Tm"]
    r = RUN["ud"] * T / (2 * math.pi)
    ts = np.linspace(0, T_SHOW, 1101)
    fm, _ = heard(T, ts, r=r, phase=PHASE)
    f.curve((ts, fm), color="accent", width=style.CURVE)
    t, fa = app_trace()
    for x, y in zip(t, fa):
        c.point(f(x, y), color="ink", r=0.9)
    for y, lab in ((RUN["fmax"], "f'_\\mathrm{max}"), (RUN["fmin"], "f'_\\mathrm{min}"), (F_TRUE, "f")):
        c.path([f(0, y), f(T_SHOW, y)], color="muted", width=style.CONSTR, dash="dashed")
        c.label(f(T_SHOW, y), lab, pos="right", gap=4)
    i = int(np.argmax(fm[ts < 1.0]))
    t1 = ts[i]
    c.path([f(t1, 4088), f(t1 + T, 4088)], color="ink", width=style.CTRL, arrow="<->")
    c.label(f(t1 + T / 2, 4088), "T", pos="above", gap=2)
    assert abs(t1 - 0.26) < 0.02
    tt = np.linspace(0, 3, 30001)
    fh, _ = heard(T, tt, r=r, phase=PHASE)
    d = np.diff(np.sign(np.diff(fh)))
    tmax, tmin = tt[np.where(d < 0)[0] + 1], tt[np.where(d > 0)[0] + 1]
    assert abs(tmin[0] - tmax[0] - 0.56) < 0.005 and abs(tmax[1] - tmin[0] - 0.90) < 0.005
