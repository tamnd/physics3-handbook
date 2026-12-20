"""M2, Chapter 3, fig:rsn-beats. The start of the motion near resonance: beats that die into the steady state.

Q = 30, f0 = 1 Hz, the drive at 0.9 omega0 switched on at rest. The motion is the steady part, of amplitude
1/sqrt((1 - 0.81)^2 + (0.9/30)^2) = 5.199 F0/k (the dashed lines), plus the free part at omega_d, which dies as
e^{-gamma t/2}. The two beat with the period 1/(f_d - f) = 10.01 s. The largest |x| is 8.34 F0/k, 1.6 times the
steady amplitude (the simulation `driven` gives the same numbers).
"""

import math

import numpy as np
from _m2_03 import amp, from_rest

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q, U, W0 = 30.0, 0.9, 2 * math.pi
T = np.linspace(0, 40, 1801)
X = from_rest(T, U, Q)
A = float(amp(U, Q))
FD = math.sqrt(1 - 1 / (4 * Q * Q))
assert round(A, 3) == 5.199 and round(1 / (FD - U), 2) == 10.01
TT = np.linspace(0, 40, 400001)
assert round(float(np.max(np.abs(from_rest(TT, U, Q)))), 2) == 8.34

ALT = ("A graph of the displacement against time from 0 to 40 seconds, for a drive at 0.9 times the natural "
       "frequency of 1 hertz switched on at rest, with Q equal to 30. The oscillation swells and shrinks in beats "
       "every 10 seconds, the first swell reaching 8.3, while the beats die away and the motion settles to the "
       "steady amplitude 5.2, marked by dashed lines.")


@figure("m2-03-beats", size=(FULL, 2.5), alt=ALT)
def beats(c):
    f = ph.Frame(c, (0, 40), (-9.5, 9.5), box=(0, -1.5, 8.4, 1.5))
    f.axes(r"t", r"x/(F_0/k)", xunit="s", xticks=[0, 10, 20, 30, 40], yticks=[-5, 0, 5], over=0.2)
    for s in (1, -1):
        c.segment(f(0, s * A), f(40, s * A), color="muted", width=style.CTRL, dash="dashed")
    f.curve((T, X), color="accent", width=style.VECTOR)
    c.label(f(40, A), r"5.20", pos="right", color="mutedtext")
    c.arrow(f(5.0, 9.0), f(15.0, 9.0), color="ink", width=style.VECTOR, both=True)
    c.label(f(10.0, 9.0), r"10\ \text{s}", pos="above")
