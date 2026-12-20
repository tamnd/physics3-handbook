"""M2, Chapter 3, fig:rsn-buildup. The start of the motion at resonance.

Q = 10, f0 = 1 Hz, the drive at omega0 switched on with the oscillator at rest. The exact motion is
x = Q (F0/k) (sin(omega0 t) - (omega0/omega_d) e^{-gamma t/2} sin(omega_d t)) (Section 3.5). Its envelope
Q (1 - e^{-gamma t/2}) (dashed) reaches 1 - 1/e = 63 % of the steady amplitude Q F0/k at t = 2/gamma = 2Q/omega0 =
3.18 s; the simulation `driven` finds 3.19 s from the maxima of the computed motion.
"""

import math

import numpy as np
from _m2_03 import from_rest

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q, W0 = 10.0, 2 * math.pi
G = W0 / Q
T = np.linspace(0, 16, 1601)
X = from_rest(T, 1.0, Q)
T63 = 2 / G
assert round(T63, 2) == 3.18
assert np.max(np.abs(X - Q * (np.sin(W0 * T) - W0 / math.sqrt(W0**2 - G**2 / 4) * np.exp(-G * T / 2)
                              * np.sin(math.sqrt(W0**2 - G**2 / 4) * T)))) < 1e-9

ALT = ("A graph of the displacement, in units of the static stretch, against time from 0 to 16 seconds. The drive is"
       " at the natural frequency of 1 hertz and is switched on at rest, with Q equal to 10. The oscillation grows "
       "inside a dashed envelope that rises like a charging capacitor toward the steady amplitude 10, marked by "
       "dashed lines. A mark at 3.18 seconds shows where the envelope has reached 63 per cent of 10.")


@figure("m2-03-buildup", size=(FULL, 2.5), alt=ALT)
def buildup(c):
    f = ph.Frame(c, (0, 16), (-11.5, 11.5), box=(0, -1.5, 8.4, 1.5))
    f.axes(r"t", r"x/(F_0/k)", xunit="s", xticks=[0, 4, 8, 12, 16], yticks=[-10, 0, 10], over=0.2)
    for s in (1, -1):
        c.segment(f(0, s * Q), f(16, s * Q), color="muted", width=style.CONSTR, dash="dotted")
        f.curve(lambda t, s=s: s * Q * (1 - math.exp(-G * t / 2)), 0, 16, color="muted", width=style.VECTOR,
                dash="dashed")
    f.curve((T, X), color="accent", width=style.VECTOR)
    y63 = Q * (1 - math.exp(-1))
    f.point(T63, y63, r=2.2)
    c.segment(f(T63, 0), f(T63, y63), color="ink", width=style.CONSTR, dash="dotted")
    c.label(f(T63, y63), r"63\,\%,\ t = 2Q/\omega_0", pos="above left")
