"""M3, Chapter 8, fig:gyr-lab-run. A computed run of the toy-gyroscope lab: a gyroscope of m = 0.060 kg with its
centre of mass l = 0.035 m from the pivot, I3 = 2.4e-5 kg m^2 and I1 = 9.6e-5 kg m^2, spun to 80 turns a second and
left to run down as f = f0 exp(-t/tau) with tau = 50 s, stopped at 25 turns a second. Its axle stays near level and
precesses at Omega = m g l/(I3 w3) (m g l/I3 = 858.1 s^-2), so the whole turns end at t_k = tau ln(1 + 2 pi k/K) with
K = m g l tau/(I3 w0): 29 turns in 57.13 s, the noise-free periods running from 3.551 s down to 1.188 s. The readings
carry a timing error of 0.03 s on each moment and 1 percent on the spin (numpy default_rng(8)). (a) The spin f
(a dot at the middle of each turn, the line the model) and the period T of each turn, from 3.56 s at the start to
1.29 s at the end, against time. (b) Omega = 2 pi/T against 1/w3, with the fit through 0 of slope 857.0 +- 5.9 s^-2
and the line m g l/I3 = 858.1 s^-2; the fit gives I3 = m g l/slope = 2.403e-5 kg m^2."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, L, I3, I1, F0, TAU, FEND = 0.060, 0.035, 2.4e-5, 9.6e-5, 80.0, 50.0, 25.0
MGL = M * k.G * L
W0 = 2 * math.pi * F0
KK = MGL * TAU / (I3 * W0)
assert round(MGL, 6) == 0.020594 and round(MGL / I3, 2) == 858.08
_om = lambda f: MGL / (I3 * 2 * math.pi * f)
assert [(round(_om(f), 3), round(2 * math.pi / _om(f), 3)) for f in (80, 60, 40, 30, 25)] == \
    [(1.707, 3.681), (2.276, 2.76), (3.414, 1.84), (4.552, 1.38), (5.463, 1.15)]
# the dip of the axle below level, 2 I1 m g l/(I3 w3)^2 rad
_dip = lambda f: math.degrees(2 * I1 * MGL / (I3 * 2 * math.pi * f) ** 2)
assert round(_dip(80), 2) == 1.56 and round(_dip(25), 2) == 15.94
TK = []
n = 1
while F0 * math.exp(-TAU * math.log(1 + 2 * math.pi * n / KK) / TAU) >= FEND:
    TK.append(TAU * math.log(1 + 2 * math.pi * n / KK))
    n += 1
T0 = np.array([0.0] + TK)
assert len(TK) == 29 and round(TK[-1], 2) == 57.13
assert round(float(T0[1] - T0[0]), 3) == 3.551 and round(float(T0[-1] - T0[-2]), 3) == 1.188
RNG = np.random.default_rng(8)
TM = T0 + RNG.normal(0, 0.03, T0.size)
PER = np.diff(TM)
MID = 0.5 * (TM[1:] + TM[:-1])
FM = F0 * np.exp(-MID / TAU) * (1 + RNG.normal(0, 0.01, MID.size))
X, Y = 1 / (2 * math.pi * FM), 2 * math.pi / PER
SLOPE = float(np.sum(X * Y) / np.sum(X * X))
ERR = float(math.sqrt(np.sum((Y - SLOPE * X) ** 2) / (X.size - 1) / np.sum(X * X)))
I3FIT = MGL / SLOPE
assert round(SLOPE, 1) == 857.0 and round(ERR, 1) == 5.9 and round(I3FIT, 8) == 2.403e-5
assert (round(float(MID[0]), 2), round(float(FM[0]), 2), round(float(PER[0]), 3)) == (1.73, 76.61, 3.564)
assert (round(float(MID[-1]), 2), round(float(FM[-1]), 2), round(float(PER[-1]), 3)) == (56.53, 26.03, 1.289)
assert I1 > I3 and 1e3 * X.min() > 2.0 and 1e3 * X.max() < 6.5 and Y.max() < 6.0
ALT = ("(a) Two graphs against time from 0 to 60 seconds. Above, the spin in turns a second falls smoothly from 80 to "
       "25, with 29 dots on the curve. Below, the period of each turn of the precession falls from about 3.6 seconds to "
       "about 1.3, the dots scattered a little about a falling dashed line. (b) A graph of the rate of precession "
       "Omega, 2 pi over the period, in radians per second, against one over the spin, in milliseconds. The 29 dots "
       "lie on a straight line through the origin, the fit of slope 857.0 per second squared, and a dashed line of "
       "slope m g l over I3, 858.1, lies almost on top of it.")


@figure("m3-08-lab-run", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def lab_run(a, b):
    tt = np.linspace(0, 60, 241)
    f = ph.Frame(a, (0, 60), (20, 85), box=(0, 1.55, 3.2, 2.55))
    f.axes("", "f", "", r"\mathrm{rev/s}", xticks=[0, 20, 40, 60], xticklabels=["", "", "", ""],
           yticks=[25, 50, 75])
    f.curve((tt, F0 * np.exp(-tt / TAU)), color="muted", width=style.CTRL)
    for t, v in zip(MID, FM):
        a.point(f(t, v), r=1.2, color="series1")
    g = ph.Frame(a, (0, 60), (0.8, 4.0), box=(0, 0, 3.2, 1.0))
    g.axes("t", "T", "s", "s", xticks=[0, 20, 40, 60], yticks=[1, 2, 3, 4])
    g.curve((tt, 2 * math.pi * I3 * 2 * math.pi * F0 * np.exp(-tt / TAU) / MGL), color="muted", width=style.CTRL,
            dash="dashed")
    for t, p in zip(MID, PER):
        a.point(g(t, p), r=1.2, color="series2")
    a.caption = "the spin and the period of each turn"

    h = ph.Frame(b, (0, 6.5), (0, 6), box=(0, 0, 3.2, 2.3))
    h.axes(r"1/\omega_3", r"\Omega", "ms", r"\mathrm{rad/s}", xticks=[0, 2, 4, 6], yticks=[0, 2, 4, 6])
    h.curve((np.array([0, 6.5]), np.array([0, 6.5e-3 * MGL / I3])), color="ink", width=style.CTRL, dash="dashed")
    h.curve((np.array([0, 6.5]), np.array([0, 6.5e-3 * SLOPE])), color="series1", width=style.CTRL)
    for x, y in zip(X, Y):
        b.point(h(1e3 * x, y), r=1.3, color="series1")
    b.label(h(3.0, 3.0e-3 * SLOPE), rf"\text{{fit }} {SLOPE:.1f}\,\mathrm{{s^{{-2}}}}", pos="above left", gap=6,
            size="small", color="series1")
    b.label(h(4.6, 4.6e-3 * MGL / I3), rf"mgl/I_3 = {MGL / I3:.1f}\,\mathrm{{s^{{-2}}}}", pos="below right", gap=4,
            size="small")
    b.caption = r"$\Omega$ against $1/\omega_3$"
