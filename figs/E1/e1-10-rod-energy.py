"""E1, Chapter 10, fig:far-rod-energy. The rod of ex:far-rails after the push stops.

The numbers of the example: m = 0.10 kg, B = 0.50 T, l = 0.20 m, R = 0.50 ohm, so tau = m R / (B^2 l^2) = 5.0 s; the
speed at t = 0 is v0 = 2.0 m/s. (a) The speed v = v0 exp(-t/tau) (rod_speed of _e1_10), with tau marked where the
speed is v0/e. (b) The kinetic energy K = m v^2 / 2 falls from K0 = 0.20 J; the heat in the resistor, the integral
of I^2 R = (B l v)^2 / R, grows; their sum stays at K0. The heat is integrated here, not taken as K0 - K.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_10 import rod_speed

M, B, ELL, R = 0.10, 0.50, 0.20, 0.50
V0 = 2.0
TAU = M * R / (B * B * ELL * ELL)
K0 = 0.5 * M * V0 * V0
assert abs(TAU - 5.0) < 1e-9 and abs(K0 - 0.20) < 1e-12

TS = np.linspace(0, 20, 2001)
VS = rod_speed(TS, V0, TAU)
KS = 0.5 * M * VS**2
P = (B * ELL * VS) ** 2 / R                       # the power into the resistor, I^2 R
QS = np.concatenate([[0.0], np.cumsum(0.5 * (P[1:] + P[:-1]) * np.diff(TS))])
assert np.max(np.abs(KS + QS - K0)) < 1e-5         # the sum stays at K0
assert abs(rod_speed(TAU, V0, TAU) - V0 / math.e) < 1e-12

ALT = ("Two graphs against the time from 0 to 20 seconds. The first shows the speed of the rod fall from 2.0 metres "
       "per second toward zero; a dotted line marks tau = 5.0 seconds, where the speed is 2.0 divided by e. The "
       "second shows the kinetic energy fall from 0.20 joules, the heat in the resistor grow from zero toward 0.20 "
       "joules, and their sum stay level at 0.20 joules.")


@figure("e1-10-rod-energy", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def rod_energy(a, b):
    f = ph.Frame(a, (0, 20), (0, 2.2), box=(0, 0, 2.6, 2.0))
    f.axes("t", "v", "s", "m/s", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.5, 1.0, 1.5, 2.0])
    f.curve((TS, VS), color="accent")
    ve = V0 / math.e
    a.path([f(TAU, 0), f(TAU, ve), f(0, ve)], color="ink", width=style.CTRL, dash="dotted")
    f.point(TAU, ve, color="accent")
    a.label(f(TAU, ve), r"v_0/e", pos="above right", gap=3)
    a.label(f(TAU, 0), r"\tau", pos="above right", gap=3)

    g = ph.Frame(b, (0, 20), (0, 0.24), box=(0, 0, 2.6, 2.0))
    g.axes("t", "", "s", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.05, 0.10, 0.15, 0.20])
    b.text(g(0, 0.24) + (0, 0.25), "energy (J)", pos="right", gap=4)
    g.curve((TS, KS + QS), color="ink", width=style.VECTOR, dash="dotted")
    g.curve((TS, QS), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((TS, KS), color="accent")
    b.label(g(2.2, float(np.interp(2.2, TS, KS))), "K", pos="above right", color="accent", gap=3)
    b.text(g(10, float(np.interp(10, TS, QS))), "heat", pos="below right", gap=3)
    b.text(g(14, K0), "sum", pos="above", gap=3)
