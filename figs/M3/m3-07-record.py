"""M3, Chapter 7, fig:rgd-record. A toss of the phone computed as phyphox would record it: Omega = 25 rad/s about
axis 2 with 5 percent about axes 1 and 3, from Euler's equations (_m3_07.spins, step 0.5 ms), sampled every 10 ms
over a flight of 0.64 s, in the axes of the phone (omega_y = omega_1, omega_x = omega_2, omega_z = -omega_3).
(a) The three parts; the grey bands lie beyond 2000 degrees a second (34.9 rad/s). (b) ln|g+-| of the sums
g+- = omega_z +- c omega_y (eq:rgd-lab-parts, c = 0.80), the dashed lines of slope +-lambda = +-19.4 per second
through the first samples, and the flat line of half the sum of the two logarithms, ln|g+ g-|/2, which stays the
same. The numbers of the text are asserted: the zero of omega_x at 0.29 s, |omega_y| up to 0.99 Omega, slopes within
1.2 percent of lambda when fitted until |omega_y| = Omega/3, 2K wandering by 2.3 percent with I1 ten percent off, and
the swings of 0.32 s about y and 0.26 s about z at 25 rad/s."""

import math

import numpy as np

import _m3_07 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OM, EPS, FL, DT, H = 25.0, 0.05, 0.64, 0.01, 5e-4
LAM = OM * k.growth()
TT, WS = k.spins([(EPS * OM, OM, EPS * OM)], FL, h=H)
W = WS[:, 0, :]
IDX = np.round(np.arange(0, FL + 1e-9, DT) / H).astype(int)
TS = TT[IDX]
WY, WX, WZ = W[IDX, 0], W[IDX, 1], -W[IDX, 2]
GP, GM = WZ + k.CLAB * WY, WZ - k.CLAB * WY
assert round(k.zeros(TT, W[:, 1])[0], 2) == 0.29 and round(float(np.max(np.abs(W[:, 0]))) / OM, 2) == 0.99
assert np.max(np.abs(W)) < k.GYRO
assert np.ptp(GP * GM) < 1e-6 * abs(GP[0] * GM[0]) and (np.all(GP * GM < 0) or np.all(GP * GM > 0))
_top = int(np.nonzero(np.abs(WY) > OM / 3)[0][0])
SLOPE = [float(np.polyfit(TS[:_top], np.log(np.abs(g[:_top])), 1)[0]) for g in (GP, GM)]
assert abs(SLOPE[0] - LAM) < 0.012 * LAM and abs(SLOPE[1] + LAM) < 0.012 * LAM
# a 10 percent error in I1 makes 2K wander by 2.3 percent over the flight
_k2 = lambda m: m @ (W.T ** 2)
_bad = _k2(np.array([1.1 * k.I1, k.I2, k.I3]))
assert round(100 * np.ptp(_bad) / _bad.mean(), 1) == 2.3 and np.ptp(_k2(np.array([k.I1, k.I2, k.I3]))) < 1e-9
# the swings about y (axis 1) and z (axis 3) at 25 rad/s
_I = (k.I1, k.I2, k.I3)
_p = lambda n, i, j: 2 * math.pi / (OM * math.sqrt((_I[n] - _I[i]) * (_I[n] - _I[j]) / (_I[i] * _I[j])))
assert round(_p(0, 1, 2), 2) == 0.32 and round(_p(2, 0, 1), 2) == 0.26
MID = 0.5 * (np.log(np.abs(GP[0])) + np.log(np.abs(GM[0])))
YB = 40
ALT = ("(a) A graph of the three parts of the angular velocity in the axes of the phone, in radians per second, "
       "against time from 0 to 0.64 seconds, sampled every 10 milliseconds. Omega x starts at 25, stays there for "
       "about a fifth of a second and then falls through zero at 0.29 seconds to near minus 25. Meanwhile omega y "
       "swings down to near minus 25 and back, and omega z makes a smaller dip to about minus 20. Grey bands above "
       "34.9 and below minus 34.9 mark where the gyroscope clips; the curves stay inside. (b) A graph of the "
       "logarithms of the two sums g plus and g minus against time. One rises and one falls along dashed straight "
       "lines of slope plus and minus 19.4 per second until about 0.25 seconds, then they bend back, always mirror "
       "images of each other about a flat line.")


@figure("m3-07-record", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def record(a, b):
    f = ph.Frame(a, (0, 0.66), (-YB, YB), box=(0, 0, 3.0, 2.1))
    for lo, hi in ((k.GYRO, YB), (-YB, -k.GYRO)):
        a.region([f(0, lo), f(0.66, lo), f(0.66, hi), f(0, hi)], color="ink", k=0.88)
    f.axes("t", r"\omega", "s", "rad/s", xticks=[0, 0.2, 0.4, 0.6], yticks=[-30, -15, 0, 15, 30], xat=-YB)
    a.path([f(0, 0), f(0.66, 0)], color="light", width=style.GRID)
    for y, col, name, pos in ((WX, "series2", r"\omega_x", "above right"), (WY, "series1", r"\omega_y", "below"),
                              (WZ, "series3", r"\omega_z", "above")):
        f.curve((TS, y), color=col, width=style.VECTOR)
        for t, v in zip(TS, y):
            a.point(f(t, v), color=col, r=0.9)
        j = int(np.argmax(np.abs(y))) if name != r"\omega_x" else 0
        a.label(f(TS[j], y[j]), name, pos=pos, color=col, size="small", gap=2)
    a.caption = r"the record at $25\,\mathrm{rad/s}$"

    lp, lm = np.log(np.abs(GP)), np.log(np.abs(GM))
    lo, hi = math.floor(min(lm.min(), lp.min())) - 0.5, math.ceil(max(lm.max(), lp.max())) + 0.5
    g = ph.Frame(b, (0, 0.66), (lo, hi), box=(0, 0, 3.0, 2.1))
    g.axes("t", r"\ln\lvert g_\pm\rvert", "s", "", xticks=[0, 0.2, 0.4, 0.6], xat=lo)
    for y, col, name in ((lp, "series2", r"g_+"), (lm, "series1", r"g_-")):
        g.curve((TS, y), color=col, width=style.VECTOR)
        for t, v in zip(TS, y):
            b.point(g(t, v), color=col, r=0.9)
    t1 = 0.3
    for y0, s in ((lp[0], LAM), (lm[0], -LAM)):
        b.path([g(0, y0), g(t1, y0 + s * t1)], color="ink", width=style.CTRL, dash="dashed")
    b.label(g(t1, lp[0] + LAM * t1), rf"+{LAM:.1f}\,\mathrm{{s^{{-1}}}}", pos="right", size="small", gap=2)
    b.label(g(t1, lm[0] - LAM * t1), rf"-{LAM:.1f}\,\mathrm{{s^{{-1}}}}", pos="right", size="small", gap=2)
    b.path([g(0, MID), g(0.66, MID)], color="muted", width=style.CTRL)
    b.label(g(0.3, MID), r"\tfrac12\ln\lvert g_+g_-\rvert", pos="above", color="mutedtext", size="small", gap=2)
    b.caption = "the two sums of the lab"
