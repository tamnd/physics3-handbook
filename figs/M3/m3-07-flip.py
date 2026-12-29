"""M3, Chapter 7, fig:rgd-flip. The time between two flips of the phone spun at Omega = 10 rad/s about axis 2,
against the start wobble epsilon (a log scale from 0.001 to 0.3): the exact time from Euler's equations
(_m3_07.spins, the time between the first two zeros of omega_2), for a start (0, Omega, epsilon Omega) about axis 3
and (epsilon Omega, Omega, 0) about axis 1, and the formula eq:rgd-flip-time, T = (2/lambda) ln(4/k') with
k' = 1.267 epsilon for the wobble about axis 3 (dashed). A tenfold drop in epsilon adds 2 ln(10)/lambda = 0.59 s.
The numbers of the text (0.89 s at 0.1, 2.07 s at 0.001, the opening toss at 1.610 s) are asserted."""

import math

import numpy as np

import _m3_07 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

OM, LAM = 10.0, k.LAM10
EPS = np.logspace(-3, math.log10(0.3), 16)
K3 = math.sqrt(k.I3 * (k.I3 - k.I1) / (k.I2 * (k.I2 - k.I1)))
K1 = math.sqrt(k.I1 * (k.I3 - k.I1) / (k.I2 * (k.I3 - k.I2)))
assert round(K3, 3) == 1.267 and round(K1, 3) == 1.009
START = [(0, OM, e * OM) for e in EPS] + [(e * OM, OM, 0) for e in EPS] + [(0.1, OM, 0.1)]
TT, WS = k.spins(START, 5.5)
T = np.array([np.diff(k.zeros(TT, WS[:, n, 1])[:2])[0] for n in range(len(START))])
T3, T1, TOPEN = T[:16], T[16:32], T[32]
FORM = lambda e: 2 / LAM * math.log(4 / (K3 * e))
assert round(FORM(0.1), 2) == 0.89 and round(FORM(0.001), 2) == 2.07 and round(T3[0], 2) == 2.07
assert round(2 * math.log(10) / LAM, 2) == 0.59
# the opening toss: the modulus of the elliptic functions from K and L (Landau, section 37), k'^2 = 1 - k^2
_w = np.array([0.1, OM, 0.1])
_m = np.array([k.I1, k.I2, k.I3])
_e2, _l2 = float(_m @ _w**2), float((_m * _w) @ (_m * _w))
_ka = (k.I3 - k.I2) * (_l2 - _e2 * k.I1) / ((k.I2 - k.I1) * (_e2 * k.I3 - _l2))
KOP = math.sqrt(1 - min(_ka, 1 / _ka))
assert round(KOP, 5) == 0.00767 and KOP < math.hypot(K3, K1) * 0.01     # the two parts partly cancel
assert round(2 / LAM * math.log(4 / KOP), 3) == 1.610 and round(TOPEN, 2) == 1.61
assert round(OM * TOPEN / (2 * math.pi), 2) == 2.56
assert np.all(T1 > T3) and np.all(np.abs(T3 - [FORM(e) for e in EPS]) < 0.04)
ALT = ("A graph of the time between two flips, in seconds, against the start wobble epsilon on a log scale from "
       "0.001 to 0.3, for a phone spun at 10 radians per second about axis 2. Two solid lines, for a wobble about "
       "axis 3 and about axis 1, fall almost straight from about 2.1 seconds at 0.001 to about 0.6 seconds at 0.3, "
       "the one for axis 1 a little higher. A dashed line, the formula, lies on the line for axis 3 and bends a "
       "little above it at the right. A tenfold step in epsilon, from 0.1 to 0.01, changes the time by 0.59 seconds, as marked.")


@figure("m3-07-flip", size=(WIDE, 2.3), alt=ALT)
def flip(c):
    f = ph.Frame(c, (-3, math.log10(0.3)), (0, 2.5), box=(0, 0, 4.2, 2.2))
    f.axes(r"\varepsilon", "T", "", "s", xticks=[-3, -2, -1], xticklabels=["0.001", "0.01", "0.1"],
           yticks=[0, 0.5, 1, 1.5, 2, 2.5])
    x = np.log10(EPS)
    f.curve((x, T3), color="series1", width=style.CURVE)
    f.curve((x, T1), color="series2", width=style.CURVE)
    xs = np.linspace(-3, math.log10(0.3), 100)
    f.curve((xs, [FORM(10 ** v) for v in xs]), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(-2.6, float(np.interp(-2.6, x, T1))), r"\text{axis 1}", pos="above right", color="series2",
            size="small", gap=2)
    c.label(f(-0.75, float(np.interp(-0.75, x, T3))), r"\text{axis 3}", pos="below left", color="series1",
            size="small", gap=2)
    # a tenfold step: from 0.1 to 0.01 along the dashed formula, which ends on it at 0.01
    ta, tb = FORM(0.1), FORM(0.01)
    c.path([f(-1, ta), f(-2, ta)], color="muted", width=style.CONSTR, dash="dashed")
    c.arrow(f(-2, ta), f(-2, tb), color="ink", width=style.CTRL, both=True)
    c.label(f(-2, 0.5 * (ta + tb)), r"0.59\,\mathrm{s}", pos="left", size="small", gap=2)
