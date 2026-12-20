"""M2, Chapter 5, fig:chn-long-wave. (a) The frequencies of the ten nuts of ex:chn-ten-nuts,
f_n = (omega_0/pi) sin(n pi/22) with omega_0 = 141.42 rad/s (6.41 Hz to 44.6 Hz), and of a smooth cord with the same
length and mass per length, f_n = n v/(2L) = 6.428 n Hz (v = 14.14 m/s, L = 1.10 m). The dashed line is the highest
frequency of the chain, omega_0/pi = 45.0 Hz. (b) omega_1/(pi v/L) against N for chains of the same length, from the
program `chain` (limit.csv, column ratio_1): 0.97450 at N = 3 up to 0.99999 at N = 200."""

import math

import numpy as np

from _m2_05 import S1, S2, table
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. a: frequency in hertz, from 0 to 70, against the mode number from 1 to 10. Open circles lie on a "
       "straight line from the origin, 6.4 hertz per mode, up to 64 hertz at mode 10. Dots start on the same line "
       "but fall below it more and more, and bend over to 44.6 hertz at mode 10, just under a dashed horizontal "
       "line at 45.0 hertz. b: the ratio omega 1 over pi v over L, from 0.97 to 1, against the number of masses N "
       "from 3 to 200 on a logarithmic scale. The dots rise from 0.975 at N equals 3 toward a dashed line at 1.")

W0 = math.sqrt(20 / 0.010 / 0.10)       # kappa = F_T/a = 200 N/m, m = 10 g
FMAX = W0 / math.pi
F1S = math.sqrt(20 / 0.10) / (2 * 1.10)


@figure("m2-05-long-wave", size=(FULL, 2.5), panels=2, alt=ALT)
def long_wave(a, b):
    f = ph.Frame(a, (0, 10.5), (0, 70), box=(0, 0, 2.3, 2.0))
    f.axes("n", "f", "", "Hz", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 20, 40, 60], grid=False)
    a.path([f(0, FMAX), f(10.5, FMAX)], color="muted", width=style.CTRL, dash="dashed")
    a.label(f(0.2, FMAX), r"45.0\ \mathrm{Hz}", pos="above right")
    f.curve(lambda x: F1S * x, 0, 10.5, color=S2, width=style.CONSTR)
    for n in range(1, 11):
        f.point(n, F1S * n, color=S2, hollow=True, r=2.3)
        f.point(n, FMAX * math.sin(n * math.pi / 22), color=S1, r=2.3)
    a.label(f(7.6, F1S * 7.6), r"nv/(2L)", pos="above left", color=S2)
    d = table("limit.csv")
    lx = np.log10(d["n_beads"])
    g = ph.Frame(b, (math.log10(2), math.log10(300)), (0.97, 1.003), box=(0, 0, 2.3, 2.0))
    ticks = [3, 10, 30, 100, 200]
    g.axes("N", r"\omega_1/(\pi v/L)", xticks=[math.log10(t) for t in ticks], xticklabels=[str(t) for t in ticks],
           yticks=[0.97, 0.98, 0.99, 1.0], yticklabels=["0.97", "0.98", "0.99", "1"], grid=False)
    b.path([g(math.log10(2), 1), g(math.log10(300), 1)], color="muted", width=style.CTRL, dash="dashed")
    g.curve((lx, d["ratio_1"]), color=S1, width=style.CONSTR)
    for x, y in zip(lx, d["ratio_1"]):
        g.point(x, y, color=S1, r=2.3)
