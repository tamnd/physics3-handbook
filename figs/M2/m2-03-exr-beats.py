"""M2, Chapter 3, fig:rsn-exr-beats. A start near resonance to read (exr:rsn-read-beats).

An oscillator with f0 = 1.00 Hz and Q = 25, at rest, is driven at 0.80 Hz from t = 0: the exact motion of Section
3.5 (from_rest in _m2_03). The free part at f_d = 0.9998 Hz beats with the steady part at 0.80 Hz with the period
1/(f_d - f) = 5.0 s, and dies away with the amplitude time 2Q/omega0 = 7.96 s. The steady amplitude is 2.77 F0/k.
"""

import math

import numpy as np
from _m2_03 import amp, from_rest

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U, Q, TMAX = 0.8, 25.0, 30.0
A = float(amp(U, Q))
FD = math.sqrt(1 - 1 / (4 * Q * Q))
T = np.linspace(0, TMAX, 1800)
X = from_rest(T, U, Q)
assert round(A, 2) == 2.77 and abs(1 / (FD - U) - 5.0) < 0.01

ALT = ("A graph of displacement in units of the static stretch, from minus 6 to 6, against time in seconds, from 0 "
       "to 30, on a grid of 1 second and 1 unit. The motion starts at zero and grows to about 4.8 in the first "
       "few seconds, then shrinks and grows again in beats that repeat every 5 seconds and fade. After about 20 "
       "seconds it is a steady oscillation of amplitude about 2.8.")


@figure("m2-03-exr-beats", size=(FULL, 2.4), alt=ALT)
def exr_beats(c):
    f = ph.Frame(c, (0, TMAX), (-6, 6), box=(0, -1.3, 8.4, 1.3))
    f.axes("t", r"x/(F_0/k)", "s", "", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[-6, -4, -2, 0, 2, 4, 6],
           over=0.2)
    for s in range(31):
        c.segment(f(s, -6), f(s, 6), color="light", width=0.2)
    for y in range(-6, 7):
        c.segment(f(0, y), f(TMAX, y), color="light", width=0.2)
    f.curve((T, X), color="accent", width=style.VECTOR)
