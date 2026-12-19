"""E1, Chapter 10, fig:far-generator-emf. The generator of ex:far-generator: N = 200 turns of area A = 0.010 m^2 in
B = 0.10 T, at f = 50 Hz, so omega = 2 pi f = 314 rad/s and the period is 20 ms.

(a) The flux linkage N Phi_B = N B A cos(omega t), with the peak N B A = 0.20 Wb. (b) The emf E = -N dPhi_B/dt =
N B A omega sin(omega t), with the peak N B A omega = 62.8 V (63 V). The emf is the numerical derivative of the flux
linkage drawn in (a). Two periods, t from 0 to 40 ms. The dotted lines at t = 0, 10, 20 and 30 ms mark the extremes of
the flux, where the emf is zero.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N, AREA, B, F = 200, 0.010, 0.10, 50.0
W = 2 * math.pi * F
PEAK_FLUX = N * B * AREA
PEAK_EMF = PEAK_FLUX * W
assert abs(PEAK_FLUX - 0.20) < 1e-12 and round(PEAK_EMF, 1) == 62.8 and round(PEAK_EMF) == 63

TS = np.linspace(0.0, 0.040, 4001)
FLUX = PEAK_FLUX * np.cos(W * TS)
EMF = -np.gradient(FLUX, TS)                     # E = -N dPhi/dt
assert abs(EMF.max() - PEAK_EMF) < 0.05 and abs(EMF.min() + PEAK_EMF) < 0.05
MARKS = [0, 10, 20, 30]                           # ms
for tm in MARKS:
    i = int(round(tm / 1000 / (TS[1] - TS[0])))
    assert abs(abs(FLUX[i]) - PEAK_FLUX) < 1e-9 and abs(EMF[i]) < 0.1     # flux extreme, emf zero

ALT = ("Two graphs against the time from 0 to 40 milliseconds, two periods. The first shows the flux linkage as a "
       "cosine wave with the peak 0.20 webers. The second shows the emf as a sine wave with the peak 63 volts. "
       "Dotted lines at 0, 10, 20 and 30 milliseconds pass through the peaks of the flux and the zeros of the emf.")


@figure("e1-10-generator-emf", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def generator_emf(a, b):
    ms = 1000 * TS
    f = ph.Frame(a, (0, 40), (-0.25, 0.25), box=(0, 0, 2.6, 2.0))
    f.axes("t", r"N\Phi_B", "ms", "Wb", xticks=[0, 10, 20, 30, 40], yticks=[-0.2, -0.1, 0, 0.1, 0.2])
    for tm in MARKS:
        a.path([f(tm, -0.25), f(tm, 0.25)], color="ink", width=style.CTRL, dash="dotted")
    f.curve((ms, FLUX), color="accent")

    g = ph.Frame(b, (0, 40), (-75, 75), box=(0, 0, 2.6, 2.0))
    g.axes("t", r"\mathcal{E}", "ms", "V", xticks=[0, 10, 20, 30, 40], yticks=[-60, -30, 0, 30, 60])
    for tm in MARKS:
        b.path([g(tm, -75), g(tm, 75)], color="ink", width=style.CTRL, dash="dotted")
    g.curve((ms, EMF), color="accent")
    b.path([g(0, PEAK_EMF), g(40, PEAK_EMF)], color="muted", width=style.CTRL, dash="dashed")
    b.label(g(40, PEAK_EMF), r"63\ \mathrm{V}", pos="right", gap=3)
