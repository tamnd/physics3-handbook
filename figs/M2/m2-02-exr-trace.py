"""M2, Chapter 2, fig:dmp-exr-trace. A recorded decay to read (exr:dmp-trace).

A mass on a spring with omega0 = 4 pi rad/s (T0 = 0.5 s) and Q = 12, released from rest at x0 = 4.0 cm; the
exact solution of Section 2.2. The maxima are at t = n T_d with T_d = 0.5004 s; the fourth after the start, at
t = 2.00 s, is 1.40 cm.
"""

import math

import numpy as np
from _m2_02 import from_rest, omega_d

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0, Q, X0 = 4 * math.pi, 12.0, 4.0
GAM = W0 / Q
TD = 2 * math.pi / omega_d(W0, GAM)
X4 = float(from_rest(np.array([4 * TD]), W0, GAM, X0)[0])
assert round(TD, 4) == 0.5004 and round(X4, 2) == 1.40

ALT = ("A graph of displacement in centimetres against time in seconds, from 0 to 4 seconds, on a fine grid. The "
       "curve starts at 4 centimetres and oscillates with a period of half a second, its maxima shrinking. Dots "
       "mark the maxima. The maximum at 2 seconds is at 1.4 centimetres.")


@figure("m2-02-exr-trace", size=(FULL, 2.3), alt=ALT)
def exr_trace(c):
    f = ph.Frame(c, (0, 4), (-4.4, 4.4), box=(0, -1.1, 8.0, 1.1))
    f.axes("t", "x", "s", "cm", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4], yticks=[-4, -3, -2, -1, 0, 1, 2, 3, 4],
           xat=0, over=0.2)
    t = np.linspace(0, 4, 1600)
    f.curve((t, from_rest(t, W0, GAM, X0)), color="accent", width=style.VECTOR)
    for n in range(8):
        f.point(n * TD, float(from_rest(np.array([n * TD]), W0, GAM, X0)[0]), color="ink", r=1.6)
