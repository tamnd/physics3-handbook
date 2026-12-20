"""E1, Chapter 11, fig:lac-exr-ring (exr:lac-ring). The voltage of the capacitor of a ringing RLC circuit, as on an
oscilloscope, over its first value. The period is 0.50 ms, and each peak is 0.80 of the one before, so
gamma = ln(1/0.80) / 0.50 ms = 446 /s and Q = w0 / (2 gamma) = 14.1."""

import math

import numpy as np
from _e1_11 import rlc_charge

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T = 0.50e-3
G = math.log(1 / 0.80) / T
WD = 2 * math.pi / T
W0 = math.hypot(WD, G)
assert round(G, 1) == 446.3 and round(W0 / (2 * G), 2) == 14.09
TS = np.linspace(0, 3.0, 901)                     # ms
VS = rlc_charge(TS * 1e-3, G, W0)
PEAKS = [rlc_charge(np.array([k * T]), G, W0)[0] for k in range(7)]
assert all(abs(PEAKS[k + 1] / PEAKS[k] - 0.80) < 1e-9 for k in range(6))

ALT = ("A graph of the voltage over its first value against time in milliseconds from 0 to 3. The voltage swings "
       "up and down six times, with a period of 0.5 milliseconds, and each peak is lower than the one before: 1, "
       "0.8, 0.64 and so on. A dot marks the top of each peak.")


@figure("e1-11-exr-ring", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def exr_ring(c):
    f = ph.Frame(c, (0, 3.0), (-1.0, 1.1), box=(0, 0, 3.6, 2.0))
    f.axes("t", "V/V_0", xunit="ms", xticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], yticks=[-1, -0.5, 0, 0.5, 1], xat=0)
    f.curve((TS, VS), color="accent", width=style.VECTOR)
    for k, p in enumerate(PEAKS):
        f.point(k * T * 1e3, p, color="ink", r=1.8)
