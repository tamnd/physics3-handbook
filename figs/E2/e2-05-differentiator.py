"""E2, Chapter 5, fig:opa-differentiator. (a) The differentiator of eq:opa-differentiator: C at the input with R_s in
series, R in the feedback, the non-inverting input at V_ref. (b) The size of the gain against the frequency on
logarithmic scales, for R = 10 kohm and C = 100 nF (RC = 1.0 ms):

the integrator with R_p = 1 Mohm, |G| = (R_p / R) / sqrt(1 + (f / f_p)^2), f_p = 1 / (2 pi R_p C) = 1.59 Hz;
the differentiator with R_s = 100 ohm, |G| = (f / f_0) / sqrt(1 + (f / f_s)^2), f_0 = 1 / (2 pi R C) = 159 Hz,
f_s = 1 / (2 pi R_s C) = 15.9 kHz.

Both are flat at 100 at their far ends and pass a gain of 1 near 159 Hz (the integrator at 159.1 Hz, the
differentiator at 159.2 Hz).
"""

import math

from _e2_01 import terminal
from _e2_02 import log_ticks
from _e2_05 import opamp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, C, R_P, R_S = 10e3, 100e-9, 1e6, 100.0
F_P, F_0, F_S = 1 / (2 * math.pi * R_P * C), 1 / (2 * math.pi * R * C), 1 / (2 * math.pi * R_S * C)


def g_int(f: float) -> float:
    return (R_P / R) / math.sqrt(1 + (f / F_P) ** 2)


def g_dif(f: float) -> float:
    return (f / F_0) / math.sqrt(1 + (f / F_S) ** 2)


assert abs(F_P - 1.59) < 0.01 and abs(F_0 - 159.2) < 0.1 and abs(F_S - 15915) < 1
assert abs(g_int(159.15) - 1) < 0.001 and abs(g_dif(159.2) - 1) < 0.001
assert abs(R / R_S - 100) < 1e-9

ALT = ("Two panels. (a) A circuit: an input terminal v in feeds a resistor R s and then a capacitor C into the minus "
       "input of an op-amp; a resistor R runs from that node over the top of the op-amp to its output, v out; the "
       "plus input goes down to V ref. (b) The size of the gain against the frequency, both on logarithmic scales, "
       "from 0.1 hertz to 100 kilohertz. A falling line, the integrator, is flat at 100 up to about 1.6 hertz and "
       "then falls by ten for each decade. A rising line, the differentiator, rises by ten for each decade and is "
       "flat at 100 above about 16 kilohertz. They cross at a gain of 1 near 159 hertz.")


@figure("e2-05-differentiator", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), alt=ALT)
def differentiator(a, b):
    p = opamp(a, (1.75, 0.75))
    ym, yp = p["-"][1], p["+"][1]
    terminal(a, (0.0, ym))
    a.label((0.0, ym), r"v_\mathrm{in}", pos="above", size="footnotesize", gap=4)
    ph.resistor(a, (0.1, ym), (0.6, ym), r"R_\mathrm{s}", size=0.4, side=1)
    ph.wire(a, [(0.0, ym), (0.1, ym)])
    ph.wire(a, [(0.6, ym), (0.75, ym)])
    ph.capacitor(a, (0.75, ym), (1.05, ym), "C", side=1)
    xn, xo = 1.3, 2.7
    ph.wire(a, [(1.05, ym), p["-"]])
    ph.junction(a, (xn, ym))
    yf = 1.5
    ph.wire(a, [(xn, ym), (xn, yf), (1.6, yf)])
    ph.resistor(a, (1.6, yf), (2.4, yf), "R", size=0.5, side=1)
    ph.wire(a, [(2.4, yf), (xo, yf), (xo, 0.75)])
    ph.wire(a, [p["out"], (3.0, 0.75)])
    ph.junction(a, (xo, 0.75))
    terminal(a, (3.0, 0.75))
    a.label((3.0, 0.75), r"v_\mathrm{out}", pos="above", size="footnotesize", gap=4)
    ph.wire(a, [p["+"], (1.45, yp), (1.45, 0.1)])
    terminal(a, (1.45, 0.1))
    a.label((1.45, 0.1), r"V_\mathrm{ref}", pos="right", size="footnotesize", gap=4)
    a.caption = "the circuit"
    # (b) the two gains on log scales; x is log10 of f in Hz, y is log10 |G|
    f = ph.Frame(b, (-1, 5), (-3, 3), box=(0, 0, 2.2, 1.75))
    f.axes("f", "|G|", "Hz", "", xticks=[-1, 5], xticklabels=["", ""], yticks=[-2, 0, 2],
           yticklabels=["0.01", "1", "100"], grid=False)
    log_ticks(b, f, -1, 5, -3, {-1: "0.1", 1: "10", 3: "10^3", 5: "10^5"})
    b.path([f(-1, 0), f(5, 0)], color="ink", width=style.CTRL, dash="dotted")
    f.curve(lambda x: math.log10(g_int(10 ** x)), -1, 5, n=300)
    lo = math.log10(F_0 / 1000 * 1.0001)
    f.curve(lambda x: math.log10(g_dif(10 ** x)), lo, 5, n=300, color="ink")
    b.label(f(-0.9, 2), r"\mathrm{integrator}", pos="above right", size="footnotesize", gap=3, color="accent")
    b.label(f(3.1, 0.45), r"\mathrm{differentiator}", pos="right", size="footnotesize", gap=3)
    b.caption = "the size of the gain"
