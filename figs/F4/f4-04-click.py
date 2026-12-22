"""F4, Chapter 4, fig:dlt-click. The shorter the tap, the farther its spectrum stays flat.

Taps of the impulse J = 0.010 N s shaped as half a sine, tau = 1.0 ms, 0.30 ms and 0.10 ms long (series1 to series3),
with the peaks pi J/(2 tau) = 15.7, 52.4 and 157 N (asserted). (a) The force against t in ms from -0.1 to 1.1. (b)
|F~| = J |pi^2 cos(w tau/2)/(pi^2 - (w tau)^2)| in mN s, w = 2 pi nu, against nu in kHz from 0 to 5; a trapezoid sum
of the transform at 880 Hz agrees with it to 1e-6 (asserted), and the three give 0.443, 0.936 and 0.993 of J there
(asserted). The dashed line marks 880 Hz.
"""

import math

import numpy as np
from _f4_04 import halfsine, halfsine_spec

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

J = 0.010
TAUS = (1.0e-3, 0.30e-3, 0.10e-3)
assert [round(math.pi * J / (2 * t), 1) for t in TAUS] == [15.7, 52.4, 157.1]
NU0 = 880.0
for tau, want in zip(TAUS, (0.443, 0.936, 0.993)):
    t = np.linspace(0, tau, 20001)
    num = abs(np.trapezoid(halfsine(t, tau, J) * np.exp(-2j * math.pi * NU0 * t), t))
    assert abs(num - J * halfsine_spec(NU0, tau)) < 1e-6 * J
    assert round(float(halfsine_spec(NU0, tau)), 3) == want
T = np.linspace(-0.1e-3, 1.1e-3, 2401)
NU = np.linspace(0, 5000, 2001)

ALT = ("(a) Three humps of force against time in milliseconds, each shaped as half a sine and with the same area: "
       "a low wide one 1 millisecond long and about 16 newtons high, a middle one, and a tall narrow one 0.1 "
       "millisecond long and about 157 newtons high. (b) The size of their spectra against the frequency from 0 "
       "to 5 kilohertz: all three start at 10 at zero frequency; the spectrum of the longest tap falls to zero "
       "near 1.5 kilohertz, the middle one falls more slowly, and that of the shortest stays almost flat. A "
       "dashed vertical line marks 880 hertz.")


@figure("f4-04-click", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def click(a, b):
    f = ph.Frame(a, (-0.1, 1.1), (0, 170), box=(0, 0, 2.3, 1.6))
    f.axes("t", "F", "ms", "N", xticks=[0, 0.5, 1.0], yticks=[0, 50, 100, 150], grid=False)
    g = ph.Frame(b, (0, 5), (0, 11.5), box=(0, 0, 2.3, 1.6))
    g.axes("\\nu", "|\\tilde{F}|", "kHz", "mN\\,s", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 5, 10], grid=False)
    b.path([g(0.88, 0.0), g(0.88, 11.5)], color="muted", width=style.CTRL, dash="dashed")
    for i, tau in enumerate(TAUS):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        f.curve((T * 1e3, halfsine(T, tau, J)), color=col, width=style.CURVE, dash=dash)
        g.curve((NU / 1e3, 1e3 * J * halfsine_spec(NU, tau)), color=col, width=style.CURVE, dash=dash)
    for tau, x, y in ((1.0, 0.7, 30.0), (0.3, 0.3, 55.0), (0.1, 0.12, 150.0)):
        a.label(f(x, y), f"\\tau = {tau:g}\\,\\mathrm{{ms}}", pos="right", size="small")
    b.label(g(0.88, 11.0), "880\\,\\mathrm{Hz}", pos="right", size="small")
    a.caption = "the taps"
    b.caption = "their spectra"
