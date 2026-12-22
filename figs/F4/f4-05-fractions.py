"""F4, Chapter 5, fig:lpl-fractions. The step response of the circuit of the opening as a sum of its fractions.

V(s) = 5 omega_0^2/(s (s^2 + 2 alpha s + omega_0^2)) = 5/s - 5 (s + 2 alpha)/((s + alpha)^2 + omega_d^2) (_f4_05).
The term 5/s gives the level 5 V (ink, dashed); the pair of poles gives -5 e^(-alpha t)(cos omega_d t + (1/3) sin
omega_d t) (ink, solid), which starts at -5 V; their sum is vstep(t) (accent). The sum equals vstep to 1e-12
(asserted), and the coefficient of each complex pole is the residue -2.5 +- 0.8333i (asserted).
"""

import numpy as np
from _f4_05 import ALPHA, V0, W0, WD, vstep

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = np.linspace(0, 6e-3, 1201)
PAIR = -V0 * np.exp(-ALPHA * T) * (np.cos(WD * T) + ALPHA / WD * np.sin(WD * T))
assert float(np.abs(V0 + PAIR - vstep(T))[1:].max()) < 1e-12
P1 = complex(-ALPHA, WD)
B = V0 * W0 ** 2 / (P1 * (P1 - P1.conjugate()))
assert abs(B - complex(-2.5, 5 / 6)) < 1e-12

ALT = ("A graph against time from 0 to 6 milliseconds, with the voltage from minus 5 to 7. A dashed level at 5 "
       "volts. A solid curve that starts at minus 5 and rings up towards 0 with shrinking swings. A coloured curve, "
       "the sum of the two, starts at 0, overshoots to about 6.75 and settles at 5.")


@figure("f4-05-fractions", size=(WIDE, 1.9), alt=ALT)
def fractions(c):
    f = ph.Frame(c, (0, 6), (-5.5, 7.5), box=(0, 0, 3.4, 1.65))
    f.axes("t", "v", "ms", "V", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-5, 0, 5], grid=False, xat=-5.5)
    c.path([f(0, 0), f(6, 0)], color="light", width=style.GRID)
    c.path([f(0, 5), f(6, 5)], color="ink", width=style.VECTOR, dash="dashed")
    f.curve((T * 1e3, PAIR), color="ink", width=style.VECTOR)
    f.curve((T * 1e3, vstep(T)), color="accent", width=style.CURVE)
    c.label(f(4.6, 5), "5/s", pos="above", size="small")
    c.text(f(2.6, -2.6), "the pair of poles", size="small")
    c.text(f(2.6, 6.6), "the sum", size="small", color="accent")
