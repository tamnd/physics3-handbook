"""E1, Chapter 10, fig:far-pipe-start. The first 60 ms of the fall of the magnet of Example far-pipe-speed in the
copper pipe, from rest (computed).

The magnet: M = 5.9 g, mu = 0.80 A m^2; the pipe: sigma = 4.9e7 S/m, w = 1.0 mm, a = 8.0 mm. The drag is k v with
k = 45 mu0^2 mu^2 sigma w / (1024 a^4) (h.pipe_drag), so M dv/dt = M g - k v, with the terminal speed
v_t = M g / k = 0.109 m/s and the time constant tau = M / k = v_t / g = 11.1 ms. From rest, v = v_t (1 - e^(-t/tau))
and x = v_t (t - tau (1 - e^(-t/tau))). (a) The speed: 63 % of v_t at tau, 99.3 % at 5 tau = 56 ms; free fall,
v = g t, for comparison. (b) The distance fallen: 4.8 mm at 5 tau. At late times x tends to the line v_t (t - tau),
so the magnet ends 11 ms behind a magnet that moves at v_t from the start, about 0.1 % of the 9.2 s of the fall
through 1 m. The magnet is a point dipole, as in the example.
"""

import numpy as np
from _e1_10 import G, pipe_drag

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MASS, MU, A, W, SIGMA = 5.9e-3, 0.80, 8.0e-3, 1.0e-3, 4.9e7
VT = MASS * G / pipe_drag(MU, A, W, SIGMA)       # m/s
TAU = VT / G                                     # s
T = np.linspace(0, 0.060, 601)                   # s
V = VT * (1 - np.exp(-T / TAU))
X = VT * (T - TAU * (1 - np.exp(-T / TAU)))      # m
T5 = 5 * TAU
X5 = VT * (T5 - TAU * (1 - np.exp(-5)))
assert f"{VT:.3f}" == "0.109" and f"{TAU * 1e3:.1f}" == "11.1"
assert f"{X5 * 1e3:.1f}" == "4.8" and f"{T5 * 1e3:.0f}" == "56"
assert abs((1 - np.exp(-5)) - 0.993) < 1e-3
assert np.allclose(np.gradient(X, T)[1:-1], V[1:-1], atol=1e-5)           # x is the integral of v
assert np.allclose(np.gradient(V, T)[1:-1], (G - G * V / VT)[1:-1], atol=0.05)   # M dv/dt = M g - k v
assert abs(TAU / (1.0 / VT) - 0.0012) < 1e-4                              # the delay is 0.1 % of the fall

ALT = ("Two graphs against the time t from 0 to 60 milliseconds after the magnet is let go. (a) The speed rises "
       "from 0 and levels off at the terminal speed of 0.109 metres per second. It reaches 63 percent of it at 11 "
       "milliseconds, while a free fall goes on along a steep straight line. (b) The distance fallen, in "
       "millimetres, curves up and then runs along a straight line that meets the time axis at 11 milliseconds. "
       "At 56 milliseconds the magnet has fallen 4.8 millimetres.")


@figure("e1-10-pipe-start", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def pipe_start(a, b):
    ms = T * 1e3
    f = ph.Frame(a, (0, 60), (0, 0.15), box=(0, 0, 4.0, 3.0))
    f.axes("t", "v", "ms", "m/s", xticks=range(0, 61, 10), yticks=[0, 0.05, 0.1, 0.15])
    a.segment(f(0, VT), f(60, VT), color="muted", width=style.CTRL, dash="dotted")
    a.label(f(60, VT), r"v_\text{t}", pos="above left", gap=2, color="muted")
    f.curve((ms[ms <= 15.3], G * T[ms <= 15.3]), color="ink", width=style.CURVE, dash="dashed")
    a.text(f(15.3, 0.15), "free fall", pos="right", gap=3, size="small")
    f.curve((ms, V), color="accent")
    a.segment(f(TAU * 1e3, 0), f(TAU * 1e3, VT * (1 - np.exp(-1))), color="muted", width=style.CTRL, dash="dotted")
    f.point(TAU * 1e3, VT * (1 - np.exp(-1)), r"\tau = 11\ \mathrm{ms}", pos="right", color="accent")
    a.caption = "speed"

    g = ph.Frame(b, (0, 60), (0, 6), box=(0, 0, 4.0, 3.0))
    g.axes("t", "x", "ms", "mm", xticks=range(0, 61, 10), yticks=range(0, 7))
    g.curve(lambda t: VT * (t - TAU * 1e3), TAU * 1e3, 60, color="ink", width=style.CURVE, dash="dashed", n=2)
    g.curve((ms, X * 1e3), color="accent")
    g.point(TAU * 1e3, 0, r"\tau", pos="right", color="ink")
    g.point(T5 * 1e3, X5 * 1e3, rf"{X5 * 1e3:.1f}\ \mathrm{{mm}}", pos="above left", color="accent")
    b.caption = "distance"
