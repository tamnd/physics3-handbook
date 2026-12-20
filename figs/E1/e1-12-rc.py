"""E1, Chapter 12, fig:mxw-rc. The capacitor of ex:mxw-one-nanofarad (C = eps0 pi R^2/d = 0.99 nF, R = 10 cm,
d = 0.28 mm) charged from a cell of V0 = 10 V through a resistor of 1.0e4 ohm: tau = RC = 9.9 microseconds, and the
voltage starts to rise at V0/tau = 1.0e6 V/s, the rate of the example. (a) V(t) = V0 (1 - exp(-t/tau)) with its
tangent at t = 0. (b) The current in the wire, I = (V0/R) exp(-t/tau), and the displacement current in the gap,
I_d = C dV/dt (eq:mxw-displacement-cv), computed here by a numerical derivative of V(t): the two agree at every t.
At t = 0 the field at the edge of the plates is mu0 I/(2 pi R) = 2.0 nT."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EPS0 = 8.8541878188e-12
MU0 = 1.25663706127e-6
CAP = EPS0 * math.pi * 0.10 ** 2 / 0.28e-3     # 0.99 nF
RES = 1.0e4
V0 = 10.0
TAU = RES * CAP                                 # 9.9e-6 s
B0 = MU0 * (V0 / RES) / (2 * math.pi * 0.10)    # 2.0e-9 T

ALT = ("Two graphs against the time in microseconds, from 0 to 40. (a) The voltage of the capacitor rises from 0 "
       "towards 10 volts and is near 10 after 40 microseconds. A dashed tangent at the start reaches 10 volts at "
       "the time constant, 9.9 microseconds. (b) The current in the wire falls from 1.0 milliampere towards zero, "
       "drawn as a curve. Open circles give the displacement current in the gap, computed from the voltage; they "
       "lie on the curve at every time. A note gives the magnetic field at the edge of the plates at the start: "
       "2.0 nanotesla.")


def volts(t_us):
    return V0 * (1 - math.exp(-t_us * 1e-6 / TAU))


@figure("e1-12-rc", size=(FULL, 2.3), panels=2, cols=2, alt=ALT)
def rc(a, b):
    f = ph.Frame(a, (0, 40), (0, 11), box=(0, 0, 3.0, 2.0))
    f.axes(r"t\;(\mu\mathrm{s})", "V", yunit="V", xticks=[0, 10, 20, 30, 40], yticks=[0, 5, 10], grid=False)
    f.curve(volts, 0, 40, color="ink")
    tau_us = TAU * 1e6
    a.path([f(0, 0), f(tau_us, V0)], color="accent", width=style.VECTOR, dash="dashed")
    a.path([f(tau_us, V0), f(40, V0)], color="muted", width=style.CTRL, dash="dashed")
    a.path([f(tau_us, 0), f(tau_us, V0)], color="muted", width=style.CTRL, dash="dotted")
    a.label(f(tau_us, 0), r"\tau", pos="above right", color="mutedtext")
    a.label(f(tau_us, V0), r"\mathrm{d}V/\mathrm{d}t", pos="above left", color="accent")
    a.caption = "the voltage of the capacitor"

    g = ph.Frame(b, (0, 40), (0, 1.1), box=(0, 0, 3.0, 2.0))
    g.axes(r"t\;(\mu\mathrm{s})", "", xticks=[0, 10, 20, 30, 40], yticks=[0, 0.5, 1.0], grid=False)
    b.label(g(0, 1.1) + np.array([0, 0.25]), r"I,\ I_d\ (\mathrm{mA})", pos="right")
    g.curve(lambda t: V0 / RES * math.exp(-t * 1e-6 / TAU) * 1e3, 0, 40, color="ink")
    ts = np.arange(2.0, 40.0, 4.0)
    h = 0.01
    idisp = [CAP * (volts(t + h) - volts(t - h)) / (2 * h * 1e-6) * 1e3 for t in ts]
    for t, i in zip(ts, idisp, strict=True):
        g.point(t, i, color="accent", hollow=True, r=2.2)
    b.label(g(9, 0.42), r"I\ \text{in the wire}", pos="above right")
    b.label(g(24, 0.22), r"I_d\ \text{in the gap}", pos="above right", color="accent")
    b.label(g(20, 0.85), rf"B_\text{{edge}}(0) = {B0 * 1e9:.1f}\ \mathrm{{nT}}", pos="center", color="mutedtext")
    b.caption = "the two currents"
